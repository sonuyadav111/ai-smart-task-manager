\# AI Usage Guide



\## AI Tool Used

OpenAI Chat Completion API



\## Purpose

AI is used to:

\- Estimate task priority

\- Estimate time required

\- Suggest structured action steps



\## Prompt Design

The prompt instructs the AI to:

\- Act as a productivity assistant

\- Return structured output including:

&nbsp; - Priority

&nbsp; - Estimated Time

&nbsp; - Steps



\## Reliability Strategy

\- Fallback response implemented in case of API failure

\- Structured output format enforced

\- External API errors handled gracefully



\## Constraints

\- No sensitive data sent to AI

\- Only task description is processed

\- API key stored in environment variable



\## Future Improvements

\- More structured JSON response

\- AI-based task categorization

\- Automatic deadline recommendations



