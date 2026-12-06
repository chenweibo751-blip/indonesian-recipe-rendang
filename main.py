#!/usr/bin/env python3
"""Write one Indonesian recipe (Rendang Daging Sapi) to /output/entry.txt.

Pure standard library. No network, no file reads outside this repo.
"""

import os

RECIPE = """Rendang Daging Sapi (Minangkabau Beef Rendang) - serves 4

Ingredients: 600 g beef chuck, 4 cm cubes; 400 ml coconut milk; 2 tbsp coconut oil; 3 shallots; 4 garlic cloves; 3 red chillies; 2 cm ginger, galangal and turmeric; 2 lemongrass stalks, bruised; 3 kaffir lime leaves; 2 tsp tamarind paste; 1 tsp salt; 1 tsp palm sugar.

1. Blend shallots, garlic, chillies, ginger, galangal and turmeric into a smooth paste.
2. Fry the paste in oil over medium heat for 3 minutes until fragrant.
3. Add beef, lemongrass and lime leaves; stir to coat well.
4. Pour in coconut milk, tamarind, salt and palm sugar; bring to a gentle simmer.
5. Cover loosely, cook on low heat for 2 hours, stirring every 15 minutes.
6. Uncover and cook 30-45 minutes more until the sauce darkens, the oil separates and the beef is fork-tender.
7. Rest 10 minutes, remove the leaves and stalks, and serve with steamed rice.

Slow, dark and deeply spiced - the beef drinks up every drop of coconut and chilli."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
