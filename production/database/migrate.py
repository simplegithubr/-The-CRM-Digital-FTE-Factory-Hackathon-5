"""
Customer Success FTE - Database Migration Manager
Simple migration system for database schema changes
"""

import asyncio
import asyncpg
import os
from datetime import datetime
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MigrationManager:
    """Manages database migrations"""

    def __init__(self):
        self.migrations_dir = Path(__file__).parent / "migrations"
        self.migrations_dir.mkdir(exist_ok=True)

    async def connect(self):
        """Connect to database"""
        self.conn = await asyncpg.connect(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            database=os.getenv("POSTGRES_DB", "fte_db"),
            user=os.getenv("POSTGRES_USER", "postgres"),
            password=os.getenv("POSTGRES_PASSWORD")
        )

    async def close(self):
        """Close database connection"""
        await self.conn.close()

    async def init_migrations_table(self):
        """Create migrations tracking table"""
        await self.conn.execute("""
            CREATE TABLE IF NOT EXISTS schema_migrations (
                id SERIAL PRIMARY KEY,
                version VARCHAR(255) UNIQUE NOT NULL,
                applied_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
            )
        """)
        logger.info("Migrations table initialized")

    async def get_applied_migrations(self):
        """Get list of applied migrations"""
        rows = await self.conn.fetch(
            "SELECT version FROM schema_migrations ORDER BY version"
        )
        return [row["version"] for row in rows]

    def get_pending_migrations(self, applied):
        """Get list of pending migrations"""
        all_migrations = sorted([
            f.stem for f in self.migrations_dir.glob("*.sql")
        ])
        return [m for m in all_migrations if m not in applied]

    async def apply_migration(self, version):
        """Apply a single migration"""
        migration_file = self.migrations_dir / f"{version}.sql"

        logger.info(f"Applying migration: {version}")

        # Read migration SQL
        with open(migration_file, 'r') as f:
            sql = f.read()

        # Execute in transaction
        async with self.conn.transaction():
            await self.conn.execute(sql)
            await self.conn.execute(
                "INSERT INTO schema_migrations (version) VALUES ($1)",
                version
            )

        logger.info(f"✓ Migration {version} applied successfully")

    async def migrate(self):
        """Run all pending migrations"""
        await self.init_migrations_table()

        applied = await self.get_applied_migrations()
        pending = self.get_pending_migrations(applied)

        if not pending:
            logger.info("No pending migrations")
            return

        logger.info(f"Found {len(pending)} pending migrations")

        for version in pending:
            await self.apply_migration(version)

        logger.info("All migrations applied successfully")

    async def rollback(self, version):
        """Rollback a specific migration"""
        rollback_file = self.migrations_dir / f"{version}_rollback.sql"

        if not rollback_file.exists():
            raise FileNotFoundError(f"Rollback file not found: {rollback_file}")

        logger.info(f"Rolling back migration: {version}")

        with open(rollback_file, 'r') as f:
            sql = f.read()

        async with self.conn.transaction():
            await self.conn.execute(sql)
            await self.conn.execute(
                "DELETE FROM schema_migrations WHERE version = $1",
                version
            )

        logger.info(f"✓ Migration {version} rolled back successfully")

    def create_migration(self, name):
        """Create a new migration file"""
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        version = f"{timestamp}_{name}"

        migration_file = self.migrations_dir / f"{version}.sql"
        rollback_file = self.migrations_dir / f"{version}_rollback.sql"

        # Create migration file
        with open(migration_file, 'w') as f:
            f.write(f"-- Migration: {name}\n")
            f.write(f"-- Created: {datetime.utcnow().isoformat()}\n\n")
            f.write("-- Add your migration SQL here\n\n")

        # Create rollback file
        with open(rollback_file, 'w') as f:
            f.write(f"-- Rollback: {name}\n")
            f.write(f"-- Created: {datetime.utcnow().isoformat()}\n\n")
            f.write("-- Add your rollback SQL here\n\n")

        logger.info(f"Created migration: {version}")
        logger.info(f"  Migration file: {migration_file}")
        logger.info(f"  Rollback file: {rollback_file}")

        return version


async def main():
    """CLI for migration management"""
    import sys

    manager = MigrationManager()

    if len(sys.argv) < 2:
        print("Usage:")
        print("  python migrate.py migrate          - Run pending migrations")
        print("  python migrate.py create <name>    - Create new migration")
        print("  python migrate.py rollback <version> - Rollback migration")
        return

    command = sys.argv[1]

    if command == "create":
        if len(sys.argv) < 3:
            print("Error: Migration name required")
            return
        name = sys.argv[2]
        manager.create_migration(name)

    elif command == "migrate":
        await manager.connect()
        try:
            await manager.migrate()
        finally:
            await manager.close()

    elif command == "rollback":
        if len(sys.argv) < 3:
            print("Error: Migration version required")
            return
        version = sys.argv[2]
        await manager.connect()
        try:
            await manager.rollback(version)
        finally:
            await manager.close()

    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    asyncio.run(main())
