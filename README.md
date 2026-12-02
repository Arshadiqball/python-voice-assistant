# Python Voice Assistant

A Python voice assistant pipeline. After speech to text, the caption is routed to an intent.

People look this up as `python voice assistant github` when they want source code they can run, read, and change.

## Features

- A caption must already be final.
- Time questions return the time intent.
- Remember stores a note.
- Anything else is unknown and does not pretend to answer.

## Quick start

```bash
python python_voice_assistant.py
python test_python_voice_assistant.py
```

## Example

```python
from python_voice_assistant import route
print(route("remember buy milk")["intent"])
```

## How it fits together

route() is the step between the recognizer and the action. The spoken reply uses the intent name.

## Limits

Wake words and audio devices stay outside this file so the routing can be tested.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
