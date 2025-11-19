import time
from models import init_db, get_session
from repositories.user import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user,
    bulk_upsert_users
)


def main():
    print("=" * 50)
    print("Python 3.14 + SQLAlchemy + PostgreSQL Demo")
    print("=" * 50)
    
    time.sleep(2)
    
    print("\n[1] Initializing database...")
    # デモなのでテーブル全消しから作り直す
    init_db()
    
    session = get_session()
    
    try:
        print("\n[2] Creating users...")
        user1 = create_user(session, "Alice Smith", "alice@example.com")
        user2 = create_user(session, "Bob Johnson", "bob@example.com")
        user3 = create_user(session, "Charlie Brown", "charlie@example.com")
        
        print("\n[3] Reading all users...")
        get_all_users(session)
        
        print("\n[4] Reading user by ID...")
        get_user_by_id(session, user1.id)
        
        print("\n[5] Updating user...")
        update_user(session, user2.id, name="Robert Johnson", email="robert@example.com")
        
        print("\n[6] Reading all users after update...")
        get_all_users(session)
        
        print("\n[7] Deleting user...")
        delete_user(session, user3.id)
        
        print("\n[8] Reading all users after deletion...")
        get_all_users(session)
        
        print("\n[9] Bulk upsert users (insert new + update existing)...")
        bulk_users = [
            {"name": "David Lee", "email": "david@example.com"},
            {"name": "Emma Wilson", "email": "emma@example.com"},
            {"name": "Frank Miller", "email": "frank@example.com"},
            {"name": "Robert Johnson Updated", "email": "robert@example.com"},  # 既存のemail（更新される）
            {"name": "Alice Smith Updated", "email": "alice@example.com"}  # 既存のemail（更新される）
        ]
        bulk_upsert_users(session, bulk_users)
        
        print("\n[10] Reading all users after bulk upsert...")
        get_all_users(session)
        
        print("\n" + "=" * 50)
        print("Demo completed successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n✗ Error occurred: {e}")
        session.rollback()
    finally:
        session.close()


if __name__ == "__main__":
    main()
