# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pydantic import BaseModel, Field
from typing import Literal, Any

from google.adk.agents import LlmAgent
from google.adk.apps import App
from google.adk.workflow import Workflow
from google.adk.events.event import Event
from google.adk.events.event_actions import EventActions
from google.genai import types

import os
import google.auth
from google.auth.exceptions import DefaultCredentialsError

# Setup environment variables safely
try:
    _, project_id = google.auth.default()
except DefaultCredentialsError:
    project_id = None

if project_id:
    os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
    os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
else:
    # Fallback to AI Studio if no GCP credentials found
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"


# 1. Define the Pydantic schema for classification
class Classification(BaseModel):
    category: Literal["shipping", "unrelated"] = Field(
        description="Select 'shipping' if the user's query is about shipping (rates, tracking, delivery, returns, packaging, shipping times). Select 'unrelated' if the query is unrelated to shipping."
    )


# 2. Define the LLM agent for classification
classifier_agent = LlmAgent(
    name="classifier_agent",
    model="gemini-1.5-flash",
    instruction="""You are a routing assistant for a customer support line of a shipping company.
Analyze the user's query and classify it into one of these categories:
- 'shipping': If the user is asking about shipping-related topics, including shipping rates, package tracking, delivery status, delivery time, return policies, shipping/packaging requirements, or missing shipments.
- 'unrelated': If the user is asking about anything else, including general conversation (e.g., 'hi', 'how are you'), code/programming, math, weather, recipes, politics, general history, etc.
""",
    output_schema=Classification,
)


# 3. Define the routing function node
def route_query(node_input: dict) -> Event:
    category = node_input.get("category", "unrelated")
    return Event(
        output=None,
        actions=EventActions(route=category),
    )


# 4. Define the LLM agent for answering shipping FAQs
shipping_faq_agent = LlmAgent(
    name="shipping_faq_agent",
    model="gemini-1.5-flash",
    instruction="""You are a friendly and professional customer support representative for a shipping company.
Your goal is to answer the user's shipping-related questions (rates, tracking, delivery times, return policies, packaging guidelines, etc.) politely, accurately, and concisely.
Maintain a helpful and customer-centric tone.
If the question is about package tracking and no tracking number is provided, politely ask the user for their tracking number.""",
)


# 5. Define the polite decline function node
def decline_node(node_input: Any) -> Event:
    msg = "I'm sorry, but I can only assist with shipping-related inquiries (such as rates, tracking, delivery, and returns)."
    return Event(
        content=types.Content(
            role="model",
            parts=[types.Part.from_text(text=msg)]
        ),
        output=msg
    )


# 6. Construct the workflow graph
root_agent = Workflow(
    name="customer_support_workflow",
    edges=[
        ('START', classifier_agent),
        (classifier_agent, route_query),
        (route_query, {"shipping": shipping_faq_agent, "unrelated": decline_node}),
    ],
    description="Customer support representative workflow for a shipping company.",
)


# 7. Create the app container
app = App(
    root_agent=root_agent,
    name="app",
)
