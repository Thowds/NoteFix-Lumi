import subprocess
import unittest
from unittest.mock import patch

from lumi_core.agents.codex_agent import CodexAgent
from lumi_core.agents.i_agent import IAgent
from lumi_core.tasks.task import Task


class CodexAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent: IAgent = CodexAgent(timeout=15)

    def create_task(
        self,
        *,
        agent: str = "codex",
        mode: str = "plan",
        prompt: str = "Analise a estrutura do projeto.",
    ) -> Task:
        return Task(
            identifier="task-1",
            objective="Planejar atividade de desenvolvimento",
            context={
                "agent": agent,
                "mode": mode,
                "prompt": prompt,
            },
        )

    def test_accepts_compatible_task(self) -> None:
        self.assertTrue(self.agent.can_execute(self.create_task()))

    def test_rejects_incompatible_task(self) -> None:
        incompatible_contexts = (
            {"agent": "text", "mode": "plan"},
            {"agent": "codex", "mode": "write"},
            {"mode": "plan"},
            {"agent": "codex"},
        )

        for context in incompatible_contexts:
            with self.subTest(context=context):
                task = Task("task-1", "Tarefa incompatível", context)
                self.assertFalse(self.agent.can_execute(task))

    @patch("lumi_core.agents.codex_agent.subprocess.run")
    def test_returns_successful_execution_result(
        self,
        run_mock,
    ) -> None:
        run_mock.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Plano gerado",
            stderr="",
        )

        result = self.agent.execute(self.create_task())

        self.assertEqual(
            result,
            {
                "stdout": "Plano gerado",
                "stderr": "",
                "returncode": 0,
            },
        )

    @patch("lumi_core.agents.codex_agent.subprocess.run")
    def test_returns_process_error_result(self, run_mock) -> None:
        run_mock.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=2,
            stdout="",
            stderr="Falha do Codex",
        )

        result = self.agent.execute(self.create_task())

        self.assertEqual(
            result,
            {
                "stdout": "",
                "stderr": "Falha do Codex",
                "returncode": 2,
            },
        )

    @patch("lumi_core.agents.codex_agent.subprocess.run")
    def test_raises_clear_error_on_timeout(self, run_mock) -> None:
        run_mock.side_effect = subprocess.TimeoutExpired(
            cmd=["codex"],
            timeout=15,
        )

        with self.assertRaisesRegex(
            TimeoutError,
            "Codex CLI timed out after 15 seconds",
        ):
            self.agent.execute(self.create_task())

    @patch("lumi_core.agents.codex_agent.subprocess.run")
    def test_raises_clear_error_when_codex_is_not_found(
        self,
        run_mock,
    ) -> None:
        run_mock.side_effect = FileNotFoundError

        with self.assertRaisesRegex(
            RuntimeError,
            "Codex CLI is not available",
        ):
            self.agent.execute(self.create_task())

    @patch("lumi_core.agents.codex_agent.subprocess.run")
    def test_sends_safe_arguments_to_subprocess(
        self,
        run_mock,
    ) -> None:
        run_mock.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="Plano",
            stderr="",
        )
        task = self.create_task(prompt="Planeje a alteração.")

        self.agent.execute(task)

        command = run_mock.call_args.args[0]
        self.assertEqual(
            command[:-1],
            [
                "codex",
                "--sandbox",
                "read-only",
                "--ask-for-approval",
                "never",
                "exec",
                "--ephemeral",
                "--ignore-user-config",
                "--color",
                "never",
                "--",
            ],
        )
        self.assertIn("Do not edit or create files.", command[-1])
        self.assertIn("Do not commit or push.", command[-1])
        self.assertIn("Respect AGENTS.md", command[-1])
        self.assertIn("Planeje a alteração.", command[-1])
        run_mock.assert_called_once_with(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
            shell=False,
        )


if __name__ == "__main__":
    unittest.main()
