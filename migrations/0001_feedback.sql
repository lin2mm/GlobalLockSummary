-- Cloudflare D1 Migration: 0001_feedback.sql
-- Create feedback table for storing engineer feedback without secrets leakage
CREATE TABLE IF NOT EXISTS feedback (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ticket TEXT UNIQUE NOT NULL,
  created_at TEXT NOT NULL,
  lang TEXT,
  page TEXT,
  category TEXT,
  message TEXT NOT NULL,
  contact TEXT,
  status TEXT DEFAULT 'new',
  notify_status TEXT,
  ua TEXT
);

CREATE INDEX IF NOT EXISTS idx_feedback_ticket ON feedback(ticket);
CREATE INDEX IF NOT EXISTS idx_feedback_created ON feedback(created_at);
