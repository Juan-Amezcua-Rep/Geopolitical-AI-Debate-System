# Geopolitical AI Debate System: Realism vs. Liberalism

An advanced multi-agent orchestration project that leverages Large Language Models (LLMs) to simulate a high-level geopolitical debate. Using Microsoft AutoGen, this application pits two distinct philosophical frameworks—**International Realism** and **International Liberalism**—against each other, moderated by an impartial AI Judge.

Unlike standard technical AI agents, this project serves as a **stress test** for advanced prompt engineering, rhetorical consistency, and logical frameworks.

---

## 🏛️ Architecture & Agent Personas

The system utilizes an Object-Oriented Orchestrator (`DebateOrchestrator`) to manage a `GroupChat` consisting of three autonomous agents:

### 1. The Realist Scholar

Programmed to view the world as an anarchic, zero-sum game. Strictly constrained to use a **Chain of Thought (CoT)** reasoning process:

* `[Power Analysis]`
* `[Vulnerability Check]`
* `[Realist Rebuttal]`

before outputting an argument.

### 2. The Liberal Scholar

Programmed to focus on absolute gains, complex interdependence, and institutions. Strictly constrained to use the **Steel-manning** rhetorical technique — forcing it to validate the opponent's strongest point before deconstructing it.

### 3. The Impartial Judge

Programmed to:

* Detect logical fallacies
* Enforce debate constraints
* Declare a winner based on rhetorical strength
* End the simulation automatically

---

## 📁 Project Structure

```text
├── core/
│   ├── config.py             # LLM configuration and environment loading
│   └── orchestrator.py       # AutoGen GroupChat and Agent instantiation
├── prompts/
│   └── system_messages.py    # Advanced prompt engineering for the Personas
├── .env.sample               # Environment variables template
├── .gitignore                # Git ignore rules
├── Dockerfile                # Containerization instructions
├── requirements.txt          # Python dependencies
└── main.py                   # CLI Entry Point
```

---

## ⚙️ Setup & Installation

### Option A: Local Python Environment

#### 1. Clone the repository

```bash
git clone <your-repo-url>
cd geopolitical-ai-debate
```

#### 2. Create virtual environment & install dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

#### 3. Configure the Environment

Copy the sample environment file and add your OpenAI API key:

```bash
cp .env.sample .env
```

Edit `.env` and insert:

```
OPENAI_API_KEY=your_key_here
```

#### 4. Run the Simulation

```bash
python main.py
```

---

### Option B: Docker (Recommended)

Ensure you have Docker installed on your machine.

#### 1. Configure the Environment

```bash
cp .env.sample .env
```

Edit `.env` and insert your API key.

#### 2. Build the Docker Image

```bash
docker build -t geopolitical-debate .
```

#### 3. Run the Container

```bash
docker run -it --env-file .env geopolitical-debate
```

---

## 🧠 Modifying the Debate

To test the agents against different geopolitical scenarios:

1. Open `main.py`
2. Modify the `debate_topic` variable
3. Run the simulation again

The agents will automatically adapt their arguments to the new topic based on their programmed philosophical frameworks.