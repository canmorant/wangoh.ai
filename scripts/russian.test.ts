import assert from "node:assert/strict";
import { countries } from "../src/data/destinations";
import { cityPageLocales, countryPageLocales, localizedGuide, placeName } from "../src/content/localized";
import { destinationDictionary } from "../src/content/i18n/destinations";
import { textKey } from "../src/content/i18n/core";
import { PUBLISHED_LOCALES } from "../src/i18n/routing";
import { translationMemory } from "../src/content/i18n/memory";

assert.equal(PUBLISHED_LOCALES[3], "ru");
const dictionary = destinationDictionary("ru");
assert.equal(dictionary[textKey("Tokyo")], "Токио");
for (const country of countries) {
  assert(countryPageLocales(country).includes("ru"), country.code);
  for (const { name } of country.cities) {
    assert(cityPageLocales(country, name).includes("ru"), name);
    assert.equal(dictionary[textKey(name)], placeName(name, "ru"), name);
    const guide = localizedGuide(country.code, name, "ru");
    if (guide) {
      assert(guide.complete, name);
      assert.match(guide.value.lede, /[а-яё]/i, name);
    }
  }
}
for (const [key, value] of translationMemory("ru")!) {
  assert.doesNotMatch(value, /[⁇�]/, key);
}
