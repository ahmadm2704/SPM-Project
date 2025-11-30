# Agent Response JSON Export Feature

## Overview
The Climate Wellness Agent now automatically saves all API responses to JSON files for analysis and record-keeping.

## How It Works

### 1. **Automatic Response Saving**
Every time you submit a request through the UI, the response is automatically captured and stored in memory:
- **Recommendations** requests
- **Weather Analysis** requests
- **Hydration Check** requests
- **Activity Scheduling** requests
- **Long-Term Memory (LTM) Statistics** requests

### 2. **Export Button**
Located in the header of the dashboard:
- **Label**: "💾 Export JSON"
- **Location**: Top right of the page, next to the agent status
- **Functionality**: Downloads all captured responses as a JSON file

### 3. **JSON File Structure**
When you export, you get a file like `climate-wellness-responses-{timestamp}.json` with the following structure:

```json
{
  "session_info": {
    "start_time": "2025-11-24T10:30:00.000Z",
    "export_time": "2025-11-24T10:45:00.000Z",
    "total_responses": 5
  },
  "responses": [
    {
      "timestamp": "2025-11-24T10:32:15.000Z",
      "type": "recommendations",
      "request": {
        "location": "Lahore",
        "activity_level": "moderate",
        "health_conditions": []
      },
      "response": {
        "results": {
          "recommendations": {
            "hydration": {...},
            "uv_protection": {...},
            "activity": {...},
            "clothing": {...}
          }
        }
      }
    },
    {
      "timestamp": "2025-11-24T10:35:20.000Z",
      "type": "weather_analysis",
      "request": {
        "location": "Lahore"
      },
      "response": {
        "results": {
          "weather_summary": {...},
          "risk_assessment": {...}
        }
      }
    },
    ...
  ]
}
```

## Features

### Response Types Captured
- `recommendations` - Wellness recommendations based on location and activity level
- `weather_analysis` - Weather conditions and risk assessment
- `hydration_check` - Hydration needs based on temperature and activity
- `schedule_activity` - Activity scheduling recommendations
- `ltm_stats` - Long-term memory statistics

### Session Information
Each export includes:
- **start_time**: When the session started (when page loaded)
- **export_time**: When the export was created
- **total_responses**: Number of responses captured

### Response Details
Each captured response includes:
- **timestamp**: When the request was made
- **type**: Type of request (recommendations, weather_analysis, etc.)
- **request**: The parameters sent to the API
- **response**: The complete API response including results

## Usage Examples

### Export All Responses
1. Click the "💾 Export JSON" button in the header
2. Browser downloads `climate-wellness-responses-{timestamp}.json`
3. File can be opened in any text editor or JSON viewer

### Process the JSON File
The exported JSON can be:
- Analyzed in spreadsheet applications (convert JSON to CSV)
- Stored in a database
- Used for machine learning training
- Shared with other applications
- Archived for compliance/audit purposes

## Code Implementation

### Key Functions

```javascript
// Save a response to memory
saveResponse(type, request, response)

// Export all responses as JSON file
exportResponsesAsJSON()

// Initialize export button
addExportButton()
```

### Storage Details
- **Location**: Browser memory (JavaScript global variable `allResponses`)
- **Persistence**: Only during current session (clears on page refresh)
- **Export Format**: JSON with pretty-printing (2-space indentation)

## Notes
- Responses are stored in **browser memory** only
- If you refresh the page, all stored responses are cleared
- Export before closing the browser to preserve data
- File size depends on number of responses (typically 1-5 KB per response)

## Browser Compatibility
- Works in all modern browsers (Chrome, Firefox, Safari, Edge)
- Uses native `Blob` and `URL.createObjectURL` APIs
- No additional libraries required

## Example Workflow

1. **Load Dashboard** → Session starts, `sessionStartTime` recorded
2. **Submit Recommendations** → Response saved to `allResponses`
3. **Analyze Weather** → Another response saved
4. **Check Hydration** → Third response saved
5. **Click Export JSON** → All 3 responses downloaded as JSON
6. **Analyze Data** → Open JSON in editor or import to analysis tool

