# Prompt2Plugin

Convert natural language prompts into Claude plugin configurations.

## Problem
Users want to create Claude plugins but lack the technical expertise to write YAML/JSON configurations manually.

## Solution
`Prompt2Plugin` is a CLI tool that converts natural language prompts into structured plugin configurations for Claude and other AI assistants.

## Usage
```bash
# Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the tool
echo "Create a plugin to fetch weather data from OpenWeatherMap" | python3 prompt2plugin.py
```

## Example
**Input**:
```text
Create a plugin to fetch weather data from OpenWeatherMap
```

**Output**:
```yaml
name: weather_data_from_openweathermap
description: Create a plugin to fetch weather data from OpenWeatherMap
api:
  endpoint: https://api.OpenWeatherMap.com/data
  method: GET
  parameters: {}
```

## Technical Architecture
- **Input**: Natural language prompt.
- **Processing**: Regex-based parser to extract key fields (name, description, API endpoints).
- **Output**: Valid YAML/JSON configuration for Claude plugins.
- **Validation**: Schema validation (planned for future releases).

## License
MIT