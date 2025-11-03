from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class NewsletterCrew():
    """NewsletterCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def newsletter_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['newsletter_writer'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def newsletter_editor(self) -> Agent:
        return Agent(
            config=self.agents_config['newsletter_editor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def grammar_reviewer(self) -> Agent:
        cfg = self.agents_config["grammar_reviewer"]
        return Agent(
            role=cfg["role"],
            goal=cfg["goal"],
            backstory=cfg["backstory"],
            verbose=True,
            allow_delegation=False,
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def newsletter_writer_task(self) -> Task:
        return Task(
            config=self.tasks_config['newsletter_writer_task'], # type: ignore[index]
            output_file='report.md'
        )
    
    @task
    def newsletter_writer_editor_task(self) -> Task:
        return Task(
            config=self.tasks_config['newsletter_writer_editor_task'], # type: ignore[index]
            output_file='report.md'
        )
    
    @task
    def spelling_grammar_review_task(self) -> Task:
        cfg = self.tasks_config["spelling_grammar_review_task"]
        reviewer = self.grammar_reviewer()  # create/get the agent here
        return Task(
            description=cfg["description"],
            expected_output=cfg["expected_output"],
            agent=reviewer,
        )
    

 

    @crew
    def crew(self) -> Crew:
        """Creates the NewsletterCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
