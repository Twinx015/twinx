# Twinx

Personal site with a home page and a live music stats page.

```
uv run twinx                       # dev server on http://localhost:5001
uv run flask --app twinx run --port 5001
uv run pytest
```

The site runs on port **5001** because the music API already owns port 5000.

## Pages

- `GET /` – home page (`global.css` + `home.css`)
- `GET /music` – listening stats fetched from the music API (`global.css` + `music.css`)

## Configuration

| Variable        | Default                                            |
| --------------- | -------------------------------------------------- |
| `MUSIC_API_URL` | `http://localhost:5000/music/fetch?key=twinzler`   |
| `PORT`          | `5001`                                             |

The music page fetches server-side, so there are no CORS issues in the browser.

## API

- `GET /api/health`
- `POST /api/echo`

Twinx015, 2026
