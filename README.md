 Autonomous AI Assistant & System Optimizer

An intelligent, self-monitoring Python-based AI assistant designed with a modular 3-file architecture. It combines machine learning intent classification for interactive user commands with a background autonomous agent that monitors system health, optimizes resources, and maintains a persistent activity log.

 Key Features

 Machine Learning Intent Engine: Uses TF-IDF vectorization and a Multinomial Naive Bayes classifier to understand natural language commands and dynamically learn new intents at runtime.

 Autonomous Background Observer: Runs a parallel background thread to continuously monitor CPU usage, RAM consumption, and cluttered directories (like Downloads).

 Modular Action Executor: Decoupled event-driven architecture that safely executes optimization and cleanup tasks with built-in error handling.

 Persistent Activity Logging: Automatically records all background optimizations, cleanups, and system events with timestamps in history.log, complete with a startup summary briefing.

 Architecture

The project is structured into three core modules:

main.py (Core Engine & CLI):

Initializes the ML intent classifier and training dataset.

Launches the background autonomous agent on startup.

Handles user queries, system health checks, app launchers, and history reviews.

brain.py (Autonomous Observer):

Monitors system metrics (CPU, RAM, file counts) in a non-blocking daemon thread.

Dispatches event payloads to the action engine when thresholds are exceeded.

actions.py (Dynamic Execution & Logging Engine):

Registers and executes event handlers (cleanup_folder, optimize_memory).

Wraps executions in try-except blocks for self-healing stability and logs activity to history.log.

 Getting Started

Prerequisites

Ensure you have Python 3.8+ installed on your system. Install the required dependencies using pip:

pip install psutil scikit-learn


Running the Assistant

Clone the repository and run the main entry point:

python main.py


 Usage Examples

Once the assistant is running, you can interact with it using natural commands:

Check System Health: "check system health", "how much ram is free"

Organize Files: "organize downloads", "clean downloads folder"

View Background Logs: "show history", "view activity log"

Developer Mode: "start coding mode" (Launches VS Code, GitHub, and dev resources)

Teach New Commands: Type any unknown phrase, and the assistant will prompt you to assign an intent and train itself on the fly!

 Project Structure

├── main.py          # Entry point, ML intent model, and user CLI
├── brain.py         # Background system observer thread
├── actions.py       # Event registry, task execution, and logger
├── history.log      # Auto-generated log of autonomous events
└── README.md        # Project documentation


 Future Scope

Implement rolling baseline anomaly detection to replace static resource thresholds.

Add voice recognition and text-to-speech responses for hands-free interaction.

Expand autonomous cleanup rules with user-configurable safety filters.
Demo-https://app.eraser.io/workspace/icfzxkMdh3ZTgTtvykcz?origin=share&diagram=Yu32JWgzPP34DJf-ARJTJ
