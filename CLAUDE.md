# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

FlipSNow is a mobile-friendly flashcard web app for studying the ServiceNow Data Foundations certification. Built with Flask and SQLite.

## Vibe

- Clean and minimal — optimized for phone use
- No clutter, just the cards
- Fast and snappy — no unnecessary animations except the card flip

## Features

- Create flashcards with two fields — question and answer
- Review mode — one card at a time, tap to flip and reveal answer
- Browse mode — scroll through all Q&A pairs
- Mobile friendly — works great on phone browser

## Rules for Claude

- Keep code simple and readable — still a learning Python environment
- Use functions — break things into small named pieces
- Add comments explaining what each function does
- Use Flask for the web framework
- Use SQLite for the database
- Mobile first design — always think phone screen first
- No unnecessary external libraries

## Python style preferences

- Descriptive variable names — no single letters except loops
- Keep functions short — if it's getting long, break it up

## Notes

- No build system, dependency manager, or test framework has been set up yet.
