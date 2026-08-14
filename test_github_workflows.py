"""Static checks for GitHub Actions workflow files."""

from pathlib import Path


def test_pr_number_step_uses_env_for_ref_name():
    text = Path(".github/workflows/ci.yml").read_text()
    # Pass user-controlled github.ref_name into the shell via an env variable
    # rather than interpolating it directly, which avoids both word splitting
    # and command substitution even if the branch name contains shell metachars.
    assert "REF_NAME: ${{ github.ref_name }}" in text
    assert """PR_NUM=$(printf '%s\n' "$REF_NAME" | grep -oE '[0-9]+$')""" in text
    assert "echo ${{ github.ref_name }}" not in text
