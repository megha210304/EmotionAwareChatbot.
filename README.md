# Emotion-Aware Chatbot

An intelligent chatbot that detects emotions in user messages and responds with empathetic, context-aware replies. Built with Python, Streamlit, and TextBlob for sentiment analysis.
<img width="1771" height="746" alt="Screenshot 2025-10-06 154942" src="https://github.com/user-attachments/assets/ebb25d27-03a2-4159-9ac5-d43e4261aea5" />
<img width="1901" height="827" alt="Screenshot 2025-10-06 155720" src="https://github.com/user-attachments/assets/803e8a99-50a9-431c-bd20-87f82b91978f" />
<img width="1888" height="867" alt="Screenshot 2025-10-06 155826" src="https://github.com/user-attachments/assets/8333b446-628e-4930-9802-6a7482c5591e" />




## Features

- **Emotion Detection**: Analyzes user messages to detect emotions using TextBlob sentiment analysis
- **Empathetic Responses**: Generates contextually appropriate responses based on detected emotions
- **User-Friendly Interface**: Clean chat interface with emoji indicators for emotions
- **Emotion Analytics**: Visualizes emotion distribution and trends over the conversation
- **Analysis Options**: Choose between simple sentiment analysis or advanced emotion detection
- **Lightweight Implementation**: Uses TextBlob for efficient and reliable sentiment analysis

## Installation

1. Clone this repository or download the files
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
streamlit run app.py
```

## Usage

1. Enter your name in the sidebar
2. Choose an analysis type:
   - Simple Sentiment - Classifies text as happy, sad, or neutral
   - Advanced Emotion Detection - Attempts to detect more nuanced emotions like joy, sadness, surprise, and neutral
3. Optionally enable confidence score display
4. Start chatting with the bot in the main chat area
5. Switch to the "Emotion Summary" tab to view analytics about your conversation

## Technical Details

- **Frontend**: Streamlit for the user interface
- **Emotion Detection**: TextBlob for sentiment analysis and emotion classification
- **Analysis Types**: Simple sentiment (positive/negative/neutral) and advanced emotion detection
- **Visualization**: Plotly for interactive charts and emotion tracking

## Deployment

This application can be deployed on Streamlit Cloud:

1. Push the code to a GitHub repository
2. Log in to [Streamlit Cloud](https://streamlit.io/cloud)
3. Create a new app and connect it to your GitHub repository
4. Deploy the app

## Requirements

- Python 3.8+
- Dependencies listed in requirements.txt

## License

MIT
