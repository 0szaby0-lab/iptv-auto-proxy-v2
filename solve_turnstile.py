import asyncio
import json
import sys
from cfsolve import Browser, CfSolveError, Profile, Widget


async def try_profile(profile: Profile, target_url: str, sitekey: str, action: str) -> str:
    browser = Browser.impersonate(profile)
    if sitekey:
        widget = Widget(sitekey=sitekey, action=action or None)
        return await browser.solve_turnstile(
            target_url,
            page_source="blank",
            widget=widget,
        )
    outcome = await browser.solve(target_url)
    if outcome.is_token and outcome.token:
        return outcome.token
    raise RuntimeError("No token returned")


async def resolve_token(target_url: str, sitekey: str = "", action: str = "") -> dict:
    errors = []
    for profile in (Profile.CHROME_149_LINUX, Profile.SAFARI_26_IOS):
        try:
            token = await try_profile(profile, target_url, sitekey, action)
            if token:
                return {"ok": True, "token": token, "profile": profile.value}
        except CfSolveError as err:
            errors.append(f"{profile.value}: {type(err).__name__}: {err}")
        except Exception as err:
            errors.append(f"{profile.value}: {err}")
    return {"ok": False, "error": " | ".join(errors)}


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://iptvload.org/free-iptv-trial-24-hours/"
    sitekey = sys.argv[2] if len(sys.argv) > 2 else ""
    action = sys.argv[3] if len(sys.argv) > 3 else ""
    result = asyncio.run(resolve_token(url, sitekey, action))
    if not result.get("ok"):
        print(f"[-] cfsolve-python hiba: {result.get('error')}", file=sys.stderr)
    print(f"\n__TURNSTILE_JSON__:{json.dumps(result)}")
