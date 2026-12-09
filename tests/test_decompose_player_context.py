"""ゴールの分解が、ゲームのプレイヤーとしての操作に分解するよう指示していること(AgentRelay の題材 B2 が足すテスト)。

実装・テストなどの開発の作業に分解しないことも、指示の中で明示する。
"""
from __future__ import annotations

from vlm_auto_replay.prompts.openai_compat_client import _TASK_INSTRUCTIONS


def test_decompose_instruction_has_player_context():
    text = _TASK_INSTRUCTIONS["decompose_goal_to_todo"]
    assert "プレイヤー" in text
    assert "ゲーム内" in text


def test_decompose_instruction_excludes_development_work():
    text = _TASK_INSTRUCTIONS["decompose_goal_to_todo"]
    assert "開発作業は含めない" in text
