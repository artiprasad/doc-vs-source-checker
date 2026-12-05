# Made-up CLI "acme" used only to demonstrate the skill.

COMMANDS = [
    {
        "name": "acme widgets list",
        "release_stage": "GA",
        "description": "Lists widgets in a region.",
        "flags": [
            {"name": "--region", "type": "string", "required": True},
        ],
    },
    {
        "name": "acme widgets create",
        "release_stage": "alpha",
        "description": "Creates a widget.",
        "flags": [
            {"name": "--name", "type": "string", "required": True},
            {"name": "--region", "type": "string", "required": True},
        ],
    },
    {
        "name": "acme widgets resize",
        "release_stage": "GA",
        "description": "Changes the size of a widget.",
        "flags": [
            {"name": "--dimensions", "type": "string", "required": True},
        ],
    },
    {
        "name": "acme widgets archive",
        "release_stage": "GA",
        "description": "Moves a widget to cold storage.",
        "flags": [
            {"name": "--name", "type": "string", "required": True},
        ],
    },
]
