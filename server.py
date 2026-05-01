"""
Flask server for the EmotionDetection web application.
Provides a web interface for emotion analysis using Watson NLP.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("EmotionDetection")


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Route to detect emotions from the given text query parameter.

    Returns:
        str: A formatted string with emotion scores and dominant emotion,
             or an error message for invalid input.
    """
    text_to_analyse = request.args.get('textToAnalyse')

    if not text_to_analyse or text_to_analyse.strip() == "":
        return "Invalid text! Please try again!"

    result = emotion_detector(text_to_analyse)

    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    anger = result['anger']
    disgust = result['disgust']
    fear = result['fear']
    joy = result['joy']
    sadness = result['sadness']
    dominant = result['dominant_emotion']

    return (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, 'fear': {fear}, "
        f"'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant}."
    )


@app.route("/")
def render_index_page():
    """
    Renders the main index page of the application.

    Returns:
        str: The rendered HTML index page.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
