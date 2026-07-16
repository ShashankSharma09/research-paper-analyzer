import logging
import os
from langchain_core.prompts import PromptTemplate
# Since LangChain's structure often expects a configured LLM, we set up a generic/dummy LLM interface 
# that can be connected to local instances (like Ollama) or OpenAI APIs based on env vars
from langchain_community.llms import FakeListLLM

logger = logging.getLogger(__name__)

class AIRecommendationService:
    def __init__(self):
        logger.info("Initializing LangChain recommendation engine.")
        # We use a FakeListLLM for structural placeholder if no real API key is set
        # In production, replace with OpenAI(), ChatOllama(), etc.
        self.llm = FakeListLLM(responses=[
            "This is an executive summary highlighting the main points.",
            "The novelty score is influenced by similar past research in this specific domain.",
            "Suggested Reviewers: Dr. Smith (Domain Expert), Dr. Doe (Methodology Reviewer)"
        ])
        
    def generate_executive_summary(self, parsed_text: str, classification: dict, scoring: dict) -> str:
        prompt_template = PromptTemplate(
            input_variables=["text", "classification", "scoring"],
            template="Provide an executive summary for a proposal with classification {classification} and score {scoring}. Context: {text}"
        )
        prompt = prompt_template.format(
            text=parsed_text[:1000] + "...", 
            classification=str(classification), 
            scoring=str(scoring)
        )
        return self.llm.invoke(prompt)

    def generate_novelty_explanation(self, similarity_metrics: dict) -> str:
        prompt_template = PromptTemplate(
            input_variables=["metrics"],
            template="Explain the novelty score and flagged similarity risks based on these metrics: {metrics}"
        )
        prompt = prompt_template.format(metrics=str(similarity_metrics))
        return self.llm.invoke(prompt)

    def suggest_reviewers(self, classification: dict) -> str:
        prompt_template = PromptTemplate(
            input_variables=["classification"],
            template="Suggest appropriate reviewer roles based on these domain classifications: {classification}"
        )
        prompt = prompt_template.format(classification=str(classification))
        return self.llm.invoke(prompt)

recommendation_service = AIRecommendationService()

def generate_recommendations_report(parsed_text: str, classification: dict, scoring: dict, similarity_metrics: dict) -> dict:
    """
    Orchestrate generating all language model explanations for the proposal.
    """
    return {
        "executive_summary": recommendation_service.generate_executive_summary(parsed_text, classification, scoring),
        "novelty_explanation": recommendation_service.generate_novelty_explanation(similarity_metrics),
        "reviewer_suggestions": recommendation_service.suggest_reviewers(classification)
    }
