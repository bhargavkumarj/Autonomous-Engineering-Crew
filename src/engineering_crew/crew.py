"""Wires up the agents and tasks declared in config/*.yaml.

The tasks run in order: design, code, frontend, test.
"""

from __future__ import annotations

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task

from engineering_crew.settings import CONTEXT7_MCP_URL, USE_CONTEXT7
from engineering_crew.tools.sandbox import sandbox_tools

# only for the lead and frontend engineer; the other two use just the standard library
_DOCS_MCP = [CONTEXT7_MCP_URL] if USE_CONTEXT7 else []


@CrewBase
class EngineeringCrew:
    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def engineering_lead(self) -> Agent:
        """Has no sandbox tools, so it can only design and not write code."""
        return Agent(config=self.agents_config["engineering_lead"], verbose=True, mcps=_DOCS_MCP)

    @agent
    def backend_engineer(self) -> Agent:
        return Agent(config=self.agents_config["backend_engineer"], verbose=True, tools=sandbox_tools)

    @agent
    def frontend_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config["frontend_engineer"],
            verbose=True,
            tools=sandbox_tools,
            mcps=_DOCS_MCP,
        )

    @agent
    def test_engineer(self) -> Agent:
        return Agent(config=self.agents_config["test_engineer"], verbose=True, tools=sandbox_tools)

    @task
    def design_task(self) -> Task:
        return Task(config=self.tasks_config["design_task"])

    @task
    def code_task(self) -> Task:
        return Task(config=self.tasks_config["code_task"])

    @task
    def frontend_task(self) -> Task:
        return Task(config=self.tasks_config["frontend_task"])

    @task
    def test_task(self) -> Task:
        return Task(config=self.tasks_config["test_task"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            tracing=True,
        )
