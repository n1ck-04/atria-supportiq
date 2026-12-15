
import hashlib

def in_canary(user_id, percent):
    bucket = int(hashlib.sha256(str(user_id).encode()).hexdigest(), 16) % 100
    return bucket < percent

def assign_variant(user_id, percent):
    return "canary" if in_canary(user_id, percent) else "stable"

def canary_share(user_ids, percent):
    if not user_ids:
        return 0.0
    return round(sum(in_canary(u, percent) for u in user_ids) / len(user_ids), 2)

def decide_release(canary_score, stable_score, margin):
    diff = round(canary_score - stable_score, 4)
    if diff >= margin:
        return "promote"
    if diff <= -margin:
        return "rollback"
    return "hold"
