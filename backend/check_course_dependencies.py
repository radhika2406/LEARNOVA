
from sqlalchemy import MetaData, Table, select, inspect
from app.db.database import engine

metadata = MetaData()

print("Connecting to database...")

with engine.connect() as conn:
    inspector = inspect(conn)
    table_names = inspector.get_table_names()

    print("Loading database tables...")

    tables = {
        name: Table(name, metadata, autoload_with=conn)
        for name in table_names
    }

    foreign_keys = {
        name: inspector.get_foreign_keys(name)
        for name in table_names
    }

    visited = {"courses": {1}}
    queue = [("courses", {1})]

    while queue:
        parent_name, parent_ids = queue.pop(0)

        for child_name in table_names:
            child = tables[child_name]

            for fk in foreign_keys[child_name]:
                if fk["referred_table"] != parent_name:
                    continue

                if len(fk["constrained_columns"]) != 1:
                    continue

                if len(fk["referred_columns"]) != 1:
                    continue

                child_col = fk["constrained_columns"][0]
                pk_columns = list(child.primary_key.columns)

                if not pk_columns:
                    continue

                stmt = select(pk_columns[0]).where(
                    child.c[child_col].in_(parent_ids)
                )

                found = set(conn.execute(stmt).scalars().all())

                previous = visited.setdefault(child_name, set())
                new_ids = found - previous

                if new_ids:
                    previous.update(new_ids)
                    queue.append((child_name, new_ids))

print("\n========== TEST COURSE DEPENDENCY AUDIT ==========")

for table_name, ids in sorted(visited.items()):
    print(f"{table_name}: {len(ids)} related records")

print("\nNo database records were modified.")

