"""CLI entrypoint for running Agentic AI Studio independently on port 8002."""

import uvicorn


def main() -> None:
    uvicorn.run(
        "agentic_ai_app.main:app",
        host="127.0.0.1",
        port=8002,
        reload=False,
    )


if __name__ == "__main__":
    main()
