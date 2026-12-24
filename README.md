# day04-ai

# Day 04 - Prompt Templates and LCEL Chains

## What I Learned

- ChatPromptTemplate helps create reusable prompts.
- Prompt templates use variables like topic and level.
- LCEL pipes connect prompts, LLMs, and output parsers.
- A chain can process information through multiple steps.
- The batch() method allows running a chain on multiple inputs.

## Today's Challenge

Built explain_chain to explain AI and LLM topics according to the learner's level.

Built study_chain as a two-step workflow:
1. Explain the topic.
2. Convert the explanation into 3 short revision points.

Tested the workflow using batch() on:
- Tokens
- Temperature
- Context Window

## Workflow Diagram

Topic + Learning Level
        |
        v
   Explain Prompt
        |
        v
       LLM
        |
        v
   Explanation
        |
        v
   Revision Prompt
        |
        v
       LLM
        |
        v
  3 Revision Points

## Workflow vs Agent

A workflow follows predefined steps, while an agent can dynamically decide which steps or tools to use based on the task.

## Outcome

Successfully built and tested a two-step study workflow using LangChain.
