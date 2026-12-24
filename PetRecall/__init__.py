"""FL4K Pet Recall for the BL3 Oak Python SDK."""
import time
import traceback
import unrealsdk
from mods_base import MODS_DIR, Game, CoopSupport, build_mod, get_pc, keybind
from ui_utils import show_hud_message

LOG = MODS_DIR / "PetRecall.log"
_last = -100.0


def log(text):
    print("[PetRecall]", text)
    try:
        with LOG.open("a", encoding="utf-8") as stream:
            stream.write(time.strftime("%Y-%m-%d %H:%M:%S ") + str(text) + "\n")
    except OSError:
        pass


def context():
    pc = get_pc(possibly_loading=True)
    pawn = pc.Pawn if pc else None
    if not pawn:
        return None
    if not pawn.HasAuthority():
        raise Unavailable("Use this in solo play or as host.")
    comp = pawn.GetComponentByClass(unrealsdk.find_class("BeastmasterCharacterComponent"))
    if not comp:
        raise Unavailable("Play as FL4K on foot.")
    pet = comp.PetActor
    if pet is None and pawn.GetPet() is not None:
        raise Unavailable("Pet is changing. Try again shortly.")
    log(f"pet={pet} active={comp.ActivePetAugment} health={pet.HealthState if pet else None}")
    return pc, pawn, comp, pet


class Unavailable(Exception):
    pass


def run(action):
    global _last
    now = time.monotonic()
    if now - _last < 0.7:
        return
    _last = now
    try:
        args = context()
        if not args:
            return
        msg = action(*args)
    except Unavailable as exc:
        msg = str(exc)
    except Exception:
        log(traceback.format_exc())
        msg = "Command failed. Check PetRecall.log."
    log(msg)
    show_hud_message("Pet Recall", msg, 1.6)


def beside(pawn, offset):
    pos = pawn.K2_GetActorLocation()
    right = pawn.GetActorRightVector()
    pos.X += offset * right.X
    pos.Y += offset * right.Y
    pos.Z += 25.0
    return pos


def recall(pc, pawn, comp, pet):
    health = unrealsdk.find_enum("EHealthState")
    if pawn.HealthState in (health.Injured, health.Dead):
        raise Unavailable("Get back on your feet first.")
    if pet is None or pet.HealthState == health.Dead:
        if not comp.ActivePetAugment:
            raise Unavailable("Select a pet in the skill tree first.")
        # Let FL4K's own component register the replacement and handle cooldowns.
        if comp.ForcePetSpawnAtLocation(beside(pawn, 175)):
            log(f"spawn accepted, current pet={comp.PetActor}")
            return "Pet summon requested."
        return "Summon refused. Try again on open ground."

    injured = pet.HealthState == health.Injured
    if injured:
        # Reuse the existing actor, so it can't leave a second pet behind.
        pet.GoFromInjuredToHealed(pc)
        if comp.PetActor != pet:
            return "Pet changed during revive. Try again."
        if pet.HealthState in (health.Injured, health.Dead):
            return "Revive pending or refused. Try again."
        pet.FillAllHealth()

    rotation = pawn.K2_GetActorRotation()
    rotation.Pitch = rotation.Roll = 0
    for offset in (175, -175, 275, -275):
        if pet.K2_TeleportTo(beside(pawn, offset), rotation):
            return "Pet revived and recalled." if injured else "Pet recalled."
    return "Revived, but no room nearby." if injured else "No room. Try open ground."


@keybind("Recall or revive pet", "P")
def recall_key():
    run(recall)


mod = build_mod(
    name="FL4K Pet Recall",
    author="Pet Recall Project",
    version="0.1.0",
    description="Call your equipped pet to your side, revive it or request a respawn. Use on foot.",
    supported_games=Game.BL3,
    coop_support=CoopSupport.HostOnly,
    keybinds=[recall_key],
)
