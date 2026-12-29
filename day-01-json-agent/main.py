"""Day 1: Strict Output Schemas with Pydantic v2 & with_structured_output.

Goal: Turn messy unstructured notes into strictly typed, validated JSON
representing a structured meeting summary and its action items.
"""

from textwrap import indent
from pathlib import Path
from typing import Literal, Optional

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

SAMPLE_DIR = Path(__file__).parent / "sample_data"


# ==============================================================================
# Step 1: Define your Pydantic v2 output schemas
# ==============================================================================

class ActionItem(BaseModel):
    '''
    A single actionable follow-up extracted from notes.
    '''
    task: str = Field(description="what needs to be done")
    owner: Optional[str] = Field(default=None, description="who is responsible; None if not mentioned.")
    due_date: Optional[str] = Field(default=None, description="deadline as mentioned; None if not mentioned.")
    priority: Literal["low", "medium", "high"] = Field(description="This tells the priority of the action.")



class MeetingSummary(BaseModel):
    '''
    Summary of the meeting/notes/conversation.
    '''
    title: str = Field(description='Tells the title of the meeting')
    note_type: Literal["meeting", "incident", "chat_thread", "fyi"] = Field(description='Tells about the type conversation/note.')
    summary: str = Field(description='concise 1-2 sentence overview')
    decisions: list[str] = Field(default_factory=list, description="list of decisions taken in the meeting")
    action_items: list[ActionItem] = Field(default_factory=list, description='list of actionable items')
    open_questions: list[str] = Field(default_factory=list, description='list of open questions/problems.') 



# ==============================================================================
# Step 2: Initialize Gemini and bind the structured output schema
# ==============================================================================
def build_extractor():
    """Return a chain that takes raw text and returns a MeetingSummary."""
    
    llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash', temperature=0)

    # TODO: Bind your MeetingSummary schema using `.with_structured_output(...)`.
    structured_llm = llm.with_structured_output(MeetingSummary)
    # ==========================================================================
    # Step 3: Build the prompt template and pipe it to the structured LLM
    # ==============================================================================
    # TODO: Create a ChatPromptTemplate with a system message and a human
    # message containing `{raw_text}`.
    # Tell the model NOT to hallucinate missing owners, dates, or action items.
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You extract structured summaries from messy notes and threads.Only use facts stated in the text; never invent missing owners, dates, or action items; return empty lists when none exist")
        ,("human", "{raw_text}")
    ])

    # TODO: Compose and return `prompt | structured_llm`.
    return prompt | structured_llm


# ==============================================================================
# Step 4: Run the extractor across all sample files
# ==============================================================================
def main() -> None:
    load_dotenv()  # loads GOOGLE_API_KEY from root .env
    extractor = build_extractor()

    sample_files = sorted(SAMPLE_DIR.glob("*.txt"))
    for path in sample_files:
        raw_text = path.read_text(encoding="utf-8")
        print(f"\n{'=' * 60}\nFILE: {path.name}\n{'=' * 60}")

        # TODO: Invoke the extractor with {"raw_text": raw_text},
        # handle potential exceptions, and print `result.model_dump_json(indent=2)`.
        result = extractor.invoke({"raw_text": raw_text})
        print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()

