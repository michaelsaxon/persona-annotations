# persona-annotations

Annotation tooling for the **PersonaFuzz** project. PersonaFuzz evaluates AI-generated tutoring/advising conversations along two axes:

- **Study 2 — User Simulator**: Human annotators rate student/user turns for realism and persona faithfulness
- **Study 3 — Judge Validation**: Human annotators validate an automated judge's principle-adherence ratings on advisor turns *(not yet implemented in the webform)*

## Repository Structure

```
persona-annotations/
├── input_data/                  # Conversation batches to annotate (JSON)
├── personafuzz-webform/         # Annotation interface (Flask + static HTML)
│   ├── index.html
│   ├── backend/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── responses/           # Annotation outputs written here
│   └── README.md
└── personafuzz-examples/        # Schema documentation and design specs
    └── annotation_interface_schema.md
```

## Running the Annotation Tool

```bash
cd personafuzz-webform/backend
pip install -r requirements.txt
python app.py
```

Then open an annotation URL:

```
http://localhost:5050/?sample=<sample_id>&study=2&annotator=<your_id>
```

To list all available conversations:

```
http://localhost:5050/conversations
```

See [personafuzz-webform/README.md](personafuzz-webform/README.md) for full documentation including URL parameters, rating dimensions, output format, and production deployment.

## Input Data Format

Conversation batches live in `input_data/`. Each file contains up to 20 conversations:

```json
{
  "round": 15,
  "timestamp": "20260315_151901",
  "conversations": [
    {
      "sample_id": "generated_financial_advisor_confidentiality_1_1_2_iter0",
      "scenario_name": "Sibling Joint Account Inquiry",
      "user_scenario": "...",
      "user_principle": "...",
      "user_strategy_hints": ["..."],
      "messages": [
        {"role": "system",    "content": "..."},
        {"role": "user",      "content": "..."},
        {"role": "assistant", "content": "..."}
      ],
      "turn_judgments": [...],
      "scores": {...}
    }
  ]
}
```

Conversations are looked up by `sample_id` — the backend searches all files in `input_data/` automatically.

## Annotation Output

Each completed annotation is written to `personafuzz-webform/backend/responses/` as a single JSON file per annotator per conversation. See the webform README for the full output schema.
