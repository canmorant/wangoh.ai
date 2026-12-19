import assert from "node:assert/strict";
import { countries } from "../src/data/destinations";
import { cityPageLocales, countryPageLocales, localizedGuide, placeName } from "../src/content/localized";
import { destinationDictionary } from "../src/content/i18n/destinations";
import { textKey } from "../src/content/i18n/core";
import { PUBLISHED_LOCALES } from "../src/i18n/routing";
import { translationMemory } from "../src/content/i18n/memory";
import { localizePath, internalPath } from "../src/i18n/paths";

assert.equal(PUBLISHED_LOCALES[4], "fr");
assert.equal(localizePath("/fransa/marsilya", "fr"), "/france/marseille");
assert.equal(internalPath("/guides-de-voyage", "fr"), "/gezi-rehberleri");
const dictionary = destinationDictionary("fr");
assert.equal(dictionary[textKey("Marsilya")], "Marseille");
for (const country of countries) {
  assert(countryPageLocales(country).includes("fr"), country.code);
  for (const { name } of country.cities) {
    assert(cityPageLocales(country, name).includes("fr"), name);
    assert.equal(dictionary[textKey(name)], placeName(name, "fr"), name);
    const guide = localizedGuide(country.code, name, "fr");
    if (guide) assert(guide.complete, name);
  }
}
for (const [key, value] of translationMemory("fr")!) {
  assert.doesNotMatch(value, /[⁇�▁]/, key);
}
