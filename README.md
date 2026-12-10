# Free Fire Dare API

A lightweight Vercel serverless API that generates Free Fire gameplay challenges and a harmless in-game penalty for failing.

## Endpoints

- `GET /dare` — one random dare
- `GET /dare?count=5` — multiple dares (1–50)
- `GET /dare?category=solo` — solo dare
- `GET /dare?category=duo`
- `GET /dare?category=squad`
- `GET /dare?category=rank`

The generator combines challenge actions, weapons, rules, maps, modes, and roles at request time. It does not store one million hand-written records; it creates a large combinatorial pool of possible challenges.

## Example response

```json
{
  "status": "success",
  "dare": "On Bermuda, win a match alone using only a pistol.",
  "penalty": "If you fail, let your squad choose your landing spot next match.",
  "difficulty": "Medium",
  "category": "solo",
  "map": "Bermuda",
  "mode": "Ranked"
}
```

## Deploy

Import this GitHub repository into Vercel. Framework preset: Other. No build command or environment variables are required.
