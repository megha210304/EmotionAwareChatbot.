import streamlit as st
import pandas as pd
import plotly.express as px
from textblob import TextBlob
import random

# Set page configuration
st.set_page_config(page_title="Emotion-Aware Chatbot", page_icon="🤖", layout="wide")

# Apply custom CSS for better styling
st.markdown("""
<style>
.chat-message {
    padding: 1.5rem; border-radius: 0.5rem; margin-bottom: 1rem; display: flex
}
.chat-message.user {
    background-color: #2b313e
}
.chat-message.bot {
    background-color: #475063
}
.chat-message .avatar {
  width: 20%;
}
.chat-message .avatar img {
  max-width: 78px;
  max-height: 78px;
  border-radius: 50%;
  object-fit: cover;
}
.chat-message .message {
  width: 80%;
  padding: 0 1.5rem;
  color: #fff;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def analyze_emotion(text, analysis_type="sentiment"):
    """Analyze the emotion or sentiment in the given text using TextBlob."""
    try:
        if not text.strip():
            return "neutral", 1.0, "😐"
        
        # Use TextBlob for analysis
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity
        subjectivity = analysis.sentiment.subjectivity
        
        # Determine emotion based on polarity and subjectivity
        if analysis_type == "advanced":
            # More nuanced emotion detection
            if polarity > 0.5:
                emotion = "joy"
                emoji = "😊"
            elif polarity > 0.2:
                emotion = "happy"
                emoji = "😊"
            elif polarity < -0.5:
                emotion = "sadness"
                emoji = "😢"
            elif polarity < -0.2:
                emotion = "sad"
                emoji = "😢"
            elif subjectivity > 0.8:
                emotion = "surprise"
                emoji = "😲"
            elif subjectivity < 0.3 and -0.2 <= polarity <= 0.2:
                emotion = "neutral"
                emoji = "😐"
            else:
                emotion = "neutral"
                emoji = "😐"
        else:
            # Simple sentiment analysis
            if polarity > 0.3:
                emotion = "happy"
                emoji = "😊"
            elif polarity < -0.3:
                emotion = "sad"
                emoji = "😢"
            else:
                emotion = "neutral"
                emoji = "😐"
        
        confidence = abs(polarity) if polarity != 0 else subjectivity
        if confidence == 0:
            confidence = 0.5  # Default confidence
            
        return emotion, confidence, emoji
        
    except Exception as e:
        st.error(f"Error analyzing emotion: {e}")
        return "neutral", 0.5, "😐"  # Default fallback

# No longer needed as functionality is integrated into analyze_emotion

@st.cache_data
def generate_response(emotion, user_message):
    """Generate a context-aware response based on detected emotion."""
    # Dictionary of response templates based on emotions
    responses = {
        "happy": [
            "That's wonderful to hear! What made your day so good?",
            "I'm glad you're feeling happy! Tell me more about it.",
            "Your positive energy is contagious! What's bringing you joy?",
            "It's great that you're in such a good mood! Anything special happen?"
        ],
        "sad": [
            "I'm sorry to hear that. I'm here for you if you want to talk about it.",
            "That sounds difficult. Would sharing more about it help?",
            "I understand that can be tough. What might help you feel better?",
            "I'm here to listen if you need someone to talk to about what's making you sad."
        ],
        "anger": [
            "I can see this is frustrating. Would you like to talk about what happened?",
            "It's okay to feel angry sometimes. Is there something specific bothering you?",
            "I understand you're upset. Taking a deep breath might help. Want to discuss it?",
            "Your feelings are valid. Would it help to talk through what's causing this?"
        ],
        "fear": [
            "It's okay to feel scared sometimes. What's concerning you?",
            "I'm here with you. Can you tell me more about what's making you afraid?",
            "That sounds frightening. Remember to breathe. Would talking about it help?",
            "Your concerns are valid. Is there something specific you're worried about?"
        ],
        "disgust": [
            "That does sound unpleasant. Would you like to talk about something else?",
            "I understand that can be off-putting. Is there anything I can help with?",
            "That's unfortunate. Would you prefer to change the subject?",
            "I see why that would bother you. What would you like to discuss instead?"
        ],
        "surprise": [
            "Wow, that's unexpected! How do you feel about it?",
            "That's quite surprising! Tell me more about your reaction.",
            "I didn't see that coming either! What happened next?",
            "That's interesting! How are you processing this surprise?"
        ],
        "neutral": [
            "I see. Would you like to tell me more about that?",
            "Interesting. What are your thoughts on this?",
            "I understand. Is there anything specific you'd like to discuss?",
            "Thanks for sharing. What else is on your mind?"
        ],
        # Map sentiment model outputs to responses
        "joy": [
            "That's wonderful to hear! What made your day so good?",
            "I'm glad you're feeling happy! Tell me more about it.",
            "Your positive energy is contagious! What's bringing you joy?",
            "It's great that you're in such a good mood! Anything special happen?"
        ],
        "sadness": [
            "I'm sorry to hear that. I'm here for you if you want to talk about it.",
            "That sounds difficult. Would sharing more about it help?",
            "I understand that can be tough. What might help you feel better?",
            "I'm here to listen if you need someone to talk to about what's making you sad."
        ]
    }
    
    # Get appropriate responses for the detected emotion
    emotion_responses = responses.get(emotion, responses["neutral"])
    
    # Select a random response from the appropriate category
    return random.choice(emotion_responses)

# Initialize session state variables if they don't exist
if "messages" not in st.session_state:
    st.session_state.messages = []

if "emotion_history" not in st.session_state:
    st.session_state.emotion_history = []

# Sidebar for settings
with st.sidebar:
    st.title("Chatbot Settings")
    user_name = st.text_input("Your Name", value="User")
    
    analysis_type = st.selectbox(
        "Choose Analysis Type",
        ["Simple Sentiment", "Advanced Emotion Detection"]
    )
    
    # Convert selection to parameter
    analysis_param = "advanced" if analysis_type == "Advanced Emotion Detection" else "sentiment"
    
    show_confidence = st.checkbox("Show emotion confidence score", value=False)
    
    st.info("💡 Type a message in the chat to start the conversation!")

# Create tabs for Chat and Analytics
tab1, tab2 = st.tabs(["Chat", "Emotion Summary"])

# Chat tab
with tab1:
    st.header("Emotion-Aware Chatbot 🤖")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])
            if "confidence" in message and show_confidence:
                st.caption(f"Detected emotion: {message['emotion']} (Confidence: {message['confidence']:.2f})")
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt, "avatar": "👤"})
        
        # Display user message
        with st.chat_message("user", avatar="👤"):
            st.write(prompt)
        
        # Get emotion from user message
        with st.spinner("Thinking..."):
            emotion, confidence, emoji = analyze_emotion(prompt, analysis_param)
            response = generate_response(emotion, prompt)
            
            # Add emotion to history for analytics
            st.session_state.emotion_history.append({
                "message": prompt,
                "emotion": emotion,
                "confidence": confidence,
                "timestamp": pd.Timestamp.now()
            })
        
        # Add bot response to chat history
        st.session_state.messages.append({
            "role": "assistant", 
            "content": f"{emoji} {response}",
            "emotion": emotion,
            "confidence": confidence,
            "avatar": "🤖"
        })
        
        # Display bot response
        with st.chat_message("assistant", avatar="🤖"):
            st.write(f"{emoji} {response}")
            if show_confidence:
                st.caption(f"Detected emotion: {emotion} (Confidence: {confidence:.2f})")

# Analytics tab
with tab2:
    st.header("Emotion Analysis Summary")
    
    if not st.session_state.emotion_history:
        st.info("Start chatting to see emotion analysis here!")
    else:
        # Create a DataFrame from emotion history
        df = pd.DataFrame(st.session_state.emotion_history)
        
        # Display emotion distribution chart
        st.subheader("Emotion Distribution")
        emotion_counts = df["emotion"].value_counts().reset_index()
        emotion_counts.columns = ["Emotion", "Count"]
        
        fig = px.pie(emotion_counts, values="Count", names="Emotion", 
                    title="Distribution of Detected Emotions",
                    color_discrete_sequence=px.colors.qualitative.Bold)
        st.plotly_chart(fig, use_container_width=True)
        
        # Display emotion timeline
        st.subheader("Emotion Timeline")
        df["time"] = df["timestamp"].dt.strftime("%H:%M:%S")
        
        timeline_fig = px.line(df, x="timestamp", y="confidence", color="emotion",
                            labels={"timestamp": "Time", "confidence": "Confidence Score"},
                            title="Emotion Confidence Over Time",
                            hover_data=["message"])
        st.plotly_chart(timeline_fig, use_container_width=True)
        
        # Display raw data if requested
        if st.checkbox("Show raw data"):
            st.write(df[["message", "emotion", "confidence", "timestamp"]])

# Footer
st.markdown("---")
st.caption("Emotion-Aware Chatbot | Built with Streamlit and Hugging Face Transformers")