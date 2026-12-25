# CPU Process Manager AI-Agent — Autonomous Linux Remediation Service

> Cross-OS autonomous system resource monitor linking an Ubuntu `psutil` telemetry and execution daemon with a cloud-hosted `FastAPI` decision engine, YAML threshold policies, and strict protected-PID safety whitelists.

---

## Architecture

```mermaid
flowchart LR
    Linux["Ubuntu Host Daemon<br/>(psutil CPU & RAM Telemetry)"] -->|"REST Telemetry Payload"| API["Cloud FastAPI Decision Agent<br/>(Threshold & Policy Evaluator)"]
    API -->|"Action: Terminate / Warn / Review"| Guard{"Local Protected-PID<br/>Safety Whitelist"}
    Guard -->|"Protected System PID"| Block["Block Kill & Log Warning"]
    Guard -->|"Safe User Process"| Exec["Execute Remediation<br/>+ Structured Audit Log"]
```

---

## Quickstart

```bash
git clone https://github.com/Ahad-Khan25/cpu_process_manager_agent.git
cd cpu_process_manager_agent
python -m venv .venv
pip install -r requirements.txt
cp .env.example .env
pytest -q
```

## License

Released under the [MIT License](./LICENSE).
