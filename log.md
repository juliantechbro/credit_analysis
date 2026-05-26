# Changelog

## 2026-05-26

### Added feature branch config
- Created feature branch for configurations
- Added OpenAI, Pandas, and Requests dependencies
- Configured Config.py to access environment variables
  - Financial Modeling Prep API - to access income statements
  - OpenAI API key and client - for future LLM integrations
  - Using SQLite3 so will setup database connections and setup through separate database branch

### Added feature branch fmp
- Created feature branch fmp for the Financial Modeling Prep API we're using for data
- Created fmp.py to test API calling and using the config.py to call the API code