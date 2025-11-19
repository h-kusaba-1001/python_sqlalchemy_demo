from sqlalchemy.dialects.postgresql import insert
from models.user import User


def create_user(session, name, email):
    user = User(name=name, email=email)
    session.add(user)
    session.commit()
    print(f"✓ Created user: {user}")
    return user


def get_all_users(session):
    users = session.query(User).all()
    print(f"\n=== All Users ({len(users)}) ===")
    for user in users:
        print(f"  {user}")
    return users


def get_user_by_id(session, user_id):
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        print(f"✓ Found user: {user}")
    else:
        print(f"✗ User with id={user_id} not found")
    return user


def update_user(session, user_id, **kwargs):
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        session.commit()
        print(f"✓ Updated user: {user}")
    else:
        print(f"✗ User with id={user_id} not found")
    return user


def delete_user(session, user_id):
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        session.delete(user)
        session.commit()
        print(f"✓ Deleted user with id={user_id}")
        return True
    else:
        print(f"✗ User with id={user_id} not found")
        return False


def bulk_upsert_users(session, users_data):
    """
    dictのリストからユーザーを一括upsert
    emailが既存の場合は更新、新規の場合は挿入
    
    Args:
        session: SQLAlchemyセッション
        users_data: [{"name": "...", "email": "..."}, ...] 形式のリスト
    """
    if not users_data:
        print("✗ No data provided for upsert")
        return
    
    stmt = insert(User).values(users_data)
    
    # emailが重複した場合は名前を更新
    stmt = stmt.on_conflict_do_update(
        index_elements=['email'],
        set_={
            'name': stmt.excluded.name
        }
    )
    
    session.execute(stmt)
    session.commit()
    
    print(f"✓ Bulk upserted {len(users_data)} users")
    return len(users_data)
