# news-image-20261203-entry

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/bangfadli121-arch/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/bangfadli121-arch/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world's news of Thursday 3 December
2026 in a single 1024x1024 image, for the make.fun competition
[news-image-20261203](https://make.fun/bounty/news-image-20261203)
("Sum up 3 December's world news in one image").

![3 December 2026 in One Image](entry.png)

## The day's news

1. **United States (lead)** — Warren Buffett, the "Oracle of Omaha",
   died at 96. Berkshire Hathaway announced on Tuesday 1 December that
   its chairman emeritus died peacefully; he had been CEO until the end
   of 2025 and gave up the chairmanship in September 2026. Tributes
   poured in from presidents to fellow investors, including Barack Obama
   and Bill Clinton. *(Berkshire Hathaway, CNN, Reuters, The Wall Street
   Journal, Barron's)*
2. **China** — Kim Jong Un arrived in Beijing by armoured train for his
   first state visit to China, the first by a North Korean leader since
   1982. Xi Jinping greeted him with a 21-gun salute at the Great Hall
   of the People; both pledged closer ties. *(Reuters, The Wall Street
   Journal)*
3. **Culture** — Sir Michael Caine, the two-time Oscar-winning British
   actor, died at 93. He died peacefully at home in London on Tuesday
   1 December, his family said; his 70-year career ran from Alfie to
   The Dark Knight. *(PEOPLE, CNN, The Wall Street Journal, Le Monde)*
4. **Ukraine** — Russian drone and missile attacks killed 24 people
   across Ukraine, officials said; the German embassy in Kyiv was
   damaged in the barrage. *(Reuters via BBC roundup, 3 December)*
5. **Alaska** — A magnitude 7.5 earthquake struck near the Aleutian
   Islands, prompting a tsunami warning. A magnitude 6.8 quake also
   shook southern Mexico and was felt in the capital.
6. **Iran** — The Washington Post reports Iran used Starlink satellites
   in attacks on U.S. forces.
7. **India** — The Lok Sabha passed the Delimitation Bill, raising
   parliament to 850 seats with a 33% women's quota.
8. **Culture** — Pantone named 'Aqua Splash' its 2027 Colour of the
   Year; Oxford University Press named 'slopaganda' its Word of the
   Year 2026.

## Run it

Render the image from scratch (Python 3 + Pillow, no network):

```sh
python3 build.py
```

Copy the rendered image to the output directory (standard library only):

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` copies the `entry.png` in this repository; `build.py` redraws
it deterministically from the story data in the script. Both runs of
`main.py` produce byte-identical output.

## Files

- `build.py` — draws the front page with Pillow from the eight stories.
- `main.py` — entry point: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`.
- `entry.png` — the rendered 1024x1024 front page.
- `owner.json`, `.makefun/owner.json` — payout wallet claim.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
