import subprocess

from lumi_core.tasks.i_task import ITask


class CodexAgent:
    """Executa o Codex CLI em modo seguro de planejamento."""

    _SAFETY_INSTRUCTIONS = """
Operate only in read-only planning mode.
Do not edit or create files.
Do not execute destructive commands.
Do not commit or push.
Do not decide architecture or create requirements.
Respect AGENTS.md and all project documentation.
Return analysis and a proposed plan only.
""".strip()

    def __init__(self, timeout: float = 60.0) -> None:
        if timeout <= 0:
            raise ValueError("timeout must be greater than zero")

        self._timeout = timeout

    def can_execute(self, task: ITask) -> bool:
        return (
            task.context.get("agent") == "codex"
            and task.context.get("mode") == "plan"
        )

    def execute(self, task: ITask) -> dict[str, str | int]:
        if not self.can_execute(task):
            raise ValueError(
                "task must target agent 'codex' in mode 'plan'"
            )

        prompt = task.context.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError(
                "task context must contain a non-empty 'prompt'"
            )

        protected_prompt = (
            f"{self._SAFETY_INSTRUCTIONS}\n\n"
            f"Requested analysis:\n{prompt}"
        )
        command = [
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
            protected_prompt,
        ]

        try:
            completed = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=self._timeout,
                check=False,
                shell=False,
            )
        except subprocess.TimeoutExpired as error:
            raise TimeoutError(
                f"Codex CLI timed out after {self._timeout} seconds"
            ) from error
        except FileNotFoundError as error:
            raise RuntimeError("Codex CLI is not available") from error

        return {
            "stdout": completed.stdout,
            "stderr": completed.stderr,
            "returncode": completed.returncode,
        }
