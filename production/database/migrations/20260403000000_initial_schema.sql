-- Migration: Initial schema
-- Created: 2026-04-03T00:00:00
-- Description: Create initial database schema for Customer Success FTE

-- This migration creates all base tables for the system
-- Run this as the first migration

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgvector";

-- Note: The full schema is in ../schema.sql
-- This migration file is a reference for the migration system
-- In production, you would either:
-- 1. Run schema.sql directly for initial setup, OR
-- 2. Copy the contents of schema.sql here

-- For tracking purposes, we'll just mark this as applied
-- The actual schema should already be created via schema.sql

SELECT 'Initial schema migration - schema.sql should be applied separately' as status;
