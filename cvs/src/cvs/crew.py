from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew

# הכלי נמצא אצלך כאן:
from .tools.custom_tool import LoadRestaurantExcelTool


@CrewBase
class RestaurantInsightsCrew:
    """Restaurant Insights crew"""

    # YAMLים יושבים אצלך תחת cvs/src/cvs/config/
    agents_config = "config/agents.yaml"
    tasks_config  = "config/tasks.yaml"

    # ---------- Agents ----------
    @agent
    def data_loader(self) -> Agent:
        return Agent(
            config=self.agents_config["data_loader"],
            tools=[LoadRestaurantExcelTool()],
            verbose=True
        )

    @agent
    def business_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["business_analyst"],
            verbose=True
        )

    @agent
    def strategy_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["strategy_advisor"],
            verbose=True
        )

    @agent
    def report_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["report_writer"],
            verbose=True
        )

    # ---------- Tasks ----------
    @task
    def load_excel_task(self) -> Task:
        return Task(
            config=self.tasks_config["load_excel_task"]
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["analysis_task"]
        )

    @task
    def strategy_task(self) -> Task:
        return Task(
            config=self.tasks_config["strategy_task"]
        )

    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_task"]
        )

    # ---------- Crew ----------
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[
                self.data_loader(),
                self.business_analyst(),
                self.strategy_advisor(),
                self.report_writer()
            ],
            tasks=[
                self.load_excel_task(),
                self.analysis_task(),
                self.strategy_task(),
                self.report_task()
            ],
            process=Process.sequential,
            planning=True,
            verbose=True
        )
