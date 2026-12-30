"""
Day 25 - AI Agent Reliability Analyzer

This module analyzes execution metrics
without requiring a live LLM.
"""


def analyze_execution(
    agent_name: str,
    latency_ms: float,
    retries: int,
    status: str
):

    if latency_ms < 0:

        raise ValueError(
            "Latency cannot be negative"
        )

    if retries < 0:

        raise ValueError(
            "Retries cannot be negative"
        )

    if status not in {
        "success",
        "failed",
        "fallback"
    }:

        raise ValueError(
            "Invalid execution status"
        )

    issues = []

    if latency_ms > 5000:

        issues.append(
            "High latency detected"
        )

    if retries >= 3:

        issues.append(
            "Excessive retries detected"
        )

    if status == "failed":

        issues.append(
            "Agent execution failed"
        )

    if status == "fallback":

        issues.append(
            "Fallback response used"
        )

    if status == "success" and not issues:

        health = "healthy"

    elif status == "failed":

        health = "critical"

    else:

        health = "warning"

    return {
        "agent": agent_name,
        "health": health,
        "issues": issues,
        "status": status
    }