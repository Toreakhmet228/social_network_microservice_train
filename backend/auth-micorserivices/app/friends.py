from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import get_db
from models import User, FriendRequest
from utils import get_current_user  # функция для токена
from fastapi import Query
from message_models import Conversation

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/")
def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "image": current_user.image,
        "friends": [{"id": f.id, "name": f.name} for f in current_user.friends],
        "followers": [{"id": f.id, "name": f.name} for f in current_user.followers],
        "following": [{"id": f.id, "name": f.name} for f in current_user.following],
    }

# Добавить друга
@router.post("/add-friend/{friend_id}")
def add_friend(friend_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    friend = db.query(User).filter(User.id == friend_id).first()
    if not friend:
        raise HTTPException(status_code=404, detail="User not found")
    if friend in current_user.friends:
        raise HTTPException(status_code=400, detail="Already friends")
    current_user.friends.append(friend)
    db.commit()
    return {"message": f"{friend.name} added as a friend"}

@router.get("/search")
def search_users(
    q: str = Query(..., min_length=1),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    users = (
        db.query(User)
        .filter(
            User.id != current_user.id,
            User.name.ilike(f"%{q}%")
        )
        .limit(10)
        .all()
    )

    return [
        {
            "id": u.id,
            "name": u.name,
            "image": u.image,
            "is_friend": u in current_user.friends
        }
        for u in users
    ]

@router.delete("/remove-friend/{friend_id}")
def remove_friend(friend_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    friend = db.query(User).filter(User.id == friend_id).first()
    if not friend or friend not in current_user.friends:
        raise HTTPException(status_code=404, detail="Friend not found")
    current_user.friends.remove(friend)
    db.commit()
    return {"message": f"{friend.name} removed from friends"}

@router.put("/update")
def update_profile(data: dict, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    current_user.name = data.get("name", current_user.name)
    current_user.image = data.get("image", current_user.image)
    db.commit()
    return {"message": "Profile updated successfully"}
from models import FriendRequest

@router.post("/friend-request/{user_id}")
def send_friend_request(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if user_id == current_user.id:
        raise HTTPException(400, "Cannot send request to yourself")

    exists = db.query(FriendRequest).filter(
        FriendRequest.from_user_id == current_user.id,
        FriendRequest.to_user_id == user_id,
        FriendRequest.status == "pending"
    ).first()

    if exists:
        raise HTTPException(400, "Request already sent")

    request = FriendRequest(
        from_user_id=current_user.id,
        to_user_id=user_id
    )

    db.add(request)
    db.commit()

    print(f"[FRIEND REQUEST] {current_user.id} -> {user_id}")

    return {"message": "Friend request sent"}


@router.get("/friend-requests")
def incoming_requests(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    requests = db.query(FriendRequest).filter(
        FriendRequest.to_user_id == current_user.id,
        FriendRequest.status == "pending"
    ).all()

    return [
        {
            "id": r.id,
            "from": {
                "id": r.from_user.id,
                "name": r.from_user.name,
                "image": r.from_user.image
            }
        }
        for r in requests
    ]

@router.post("/friend-request/{request_id}/accept")
def accept_request(
    request_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    req = db.query(FriendRequest).filter_by(id=request_id).first()

    if not req or req.to_user_id != current_user.id:
        raise HTTPException(404, "Request not found")

    current_user.friends.append(req.from_user)
    req.status = "accepted"

    # Создаем разговор между пользователями
    existing_conv = db.query(Conversation).filter(
        ((Conversation.user1_id == current_user.id) & (Conversation.user2_id == req.from_user_id)) |
        ((Conversation.user1_id == req.from_user_id) & (Conversation.user2_id == current_user.id))
    ).first()

    if not existing_conv:
        new_conv = Conversation(
            user1_id=current_user.id,
            user2_id=req.from_user_id
        )
        db.add(new_conv)

    db.commit()

    print(f"[FRIEND ACCEPTED] {req.from_user_id} <-> {current_user.id}")

    return {"message": "Friend added"}

@router.post("/friend-request/{request_id}/reject")
def reject_request(
    request_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    req = db.query(FriendRequest).filter_by(id=request_id).first()

    if not req or req.to_user_id != current_user.id:
        raise HTTPException(404, "Request not found")

    req.status = "rejected"
    db.commit()

    print(f"[FRIEND REJECTED] {req.from_user_id} -> {current_user.id}")

    return {"message": "Request rejected"}


@router.get("/get-my-friends")
def get_my_friends(
    current_user: User = Depends(get_current_user),
):
    ffff = [{"id": f.id, "name": f.name, "image": f.image}
        for f in current_user.friends]
    
    if ffff:
        return ffff
    return HTTPException(400, "you along you dont have friends")
