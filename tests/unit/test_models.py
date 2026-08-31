import unittest

from packages.core import Agent, Engine, KnowledgeGraph, MLModel, Task


class DummyModel(MLModel):
    def predict(self, input_data):
        return {"prediction": input_data * 2}


class TestMLModelIntegration(unittest.TestCase):
    def test_model_prediction(self):
        model = DummyModel()

        result = model.predict(5)

        self.assertEqual(result, {"prediction": 10})

    def test_agent_executes_task_with_model(self):
        model = DummyModel()
        agent = Agent(
            id="agent-1",
            capabilities=["ml"],
            model=model,
        )

        task = Task(
            id="task-1",
            requirements="ml",
            input_data=5,
        )

        agent.assign_task(task)
        agent.execute_task(task)

        self.assertEqual(task.agent_id, "agent-1")
        self.assertEqual(task.result, {"prediction": 10})
        self.assertEqual(task.status, "completed")

    def test_engine_executes_ml_task(self):
        model = DummyModel()
        agent = Agent(
            id="agent-1",
            capabilities=["ml"],
            model=model,
        )

        engine = Engine(KnowledgeGraph())
        engine.register_agent(agent)

        task = Task(
            id="task-1",
            requirements="ml",
            input_data=5,
        )

        engine.assign_task(task)
        engine.execute_tasks()

        self.assertEqual(task.agent_id, "agent-1")
        self.assertEqual(task.result, {"prediction": 10})
        self.assertEqual(task.status, "completed")

    def test_agent_without_model_does_not_execute_ml_task(self):
        agent = Agent(
            id="agent-1",
            capabilities=["ml"],
        )

        task = Task(
            id="task-1",
            requirements="ml",
            input_data=5,
        )

        agent.assign_task(task)
        agent.execute_task(task)

        self.assertIsNone(task.result)
        self.assertEqual(task.status, "pending")


if __name__ == "__main__":
    unittest.main()