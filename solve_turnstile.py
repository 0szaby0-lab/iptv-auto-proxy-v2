import asyncio
import json
import sys
from cfsolve import Browser, CfSolveError, Profile, Widget


async def resolve_token(target_url: str, sitekey: str = "", action: str = "") -> dict:
    try:
        browser = Browser.impersonate(Profile.CHROME_149_LINUX)
        if sitekey:
            widget = Widget(sitekey=sitekey, action=action or None)
            token = await browser.solve_turnstile(
                target_url,
                page_source="blank",
                widget=widget,
            )
            return {"ok": True, "token": token}

        outcome = await browser.solve(target_url)
        if outcome.is_token and outcome.token:
            return {"ok": True, "token": outcome.token}
        return {"ok": False, "error": "No token returned"}
    except CfSolveError as err:
        return {"ok": False, "error": f"{type(err).__name__}: {err}"}
    except Exception as err:
        return {"ok": False, "error": str(err)}


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://iptvload.org/free-iptv-trial-24-hours/"
    sitekey = sys.argv[2] if len(sys.argv) > 2 else ""
    action = sys.argv[3] if len(sys.argv) > 3 else ""
    result = asyncio.run(resolve_token(url, sitekey, action))
    if not result.get("ok"):
        print(f"[-] cfsolve-python hiba: {result.get('error')}", file=sys.stderr)
    print(f"\n__TURNSTILE_JSON__:{json.dumps(result)}")
