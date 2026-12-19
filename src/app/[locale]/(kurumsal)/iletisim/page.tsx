import type { Metadata } from "next";
import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import { resolveLocale } from "@/i18n/server";
import { OG_LOCALE, contentSeo, localizedUrl } from "@/i18n/seo";
import { legalPageLocales, legalTextLocale } from "@/components/legal/locales";
import ContactEn from "@/components/legal/en/Contact";
import ContactEs from "@/components/legal/es/Contact";
import ContactRu from "@/components/legal/ru/Contact";
import ContactFr from "@/components/legal/fr/Contact";
import JsonLd from "@/components/guide/JsonLd";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";
import { SITE, absolute } from "@/lib/site";
import { ogImage } from "@/lib/ogImage";
import { HERO_PLATE } from "@/lib/heroPlate";

type Props = { params: Promise<{ locale: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const locale = await resolveLocale(params);
  const t = await getTranslations({ locale, namespace: "Corporate.contact" });
  const title = t("title");
  const description = t("description");
  // Metin Türkçe, İngilizce ve İspanyolca; diğer dillerde canonical Türkçe sürüm, noindex.
  const seo = contentSeo("/iletisim", locale, legalPageLocales());
  const translated = legalTextLocale(locale) === locale;
  return {
    title,
    description,
    alternates: seo.alternates,
    ...(seo.robots ? { robots: seo.robots } : {}),
    openGraph: {
      type: "website",
      locale: translated ? OG_LOCALE[locale] : SITE.locale,
      siteName: SITE.name,
      title,
      description,
      url: translated ? localizedUrl("/iletisim", locale) : absolute("/iletisim"),
      images: [ogImage(HERO_PLATE, SITE.name)!],
    },
  };
}

export default async function ContactPage({ params }: Props) {
  const locale = await resolveLocale(params);
  const text = legalTextLocale(locale);
  const description = (await getTranslations("Corporate.contact"))("description");
  return (
    <>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "ContactPage",
          name: { tr: "Wangoh İletişim", en: "Contact Wangoh", es: "Contacto con Wangoh", ru: "Связаться с Wangoh", fr: "Contacter Wangoh" }[text],
          url: localizedUrl("/iletisim", text),
          description,
          mainEntity: {
            "@type": "Organization",
            name: SITE.name,
            url: SITE.url,
            email: SITE.email,
            contactPoint: {
              "@type": "ContactPoint",
              contactType: "customer support",
              email: SITE.email,
              availableLanguage: ["Turkish"],
            },
          },
        }}
      />
      {text === "en" ? (
        <ContactEn />
      ) : text === "es" ? (
        <ContactEs />
      ) : text === "ru" ? (
        <ContactRu />
      ) : text === "fr" ? (
        <ContactFr />
      ) : (
        <LegalPage
          eyebrow="Bize yazın"
          title="İletişim"
          summary="Bir rehberde düzeltilmesi gereken bilgi mi gördünüz, yeni bir rota mı önermek istiyorsunuz? Mesajınızı doğru bağlamla birlikte ilettiğinizde daha hızlı değerlendirebiliriz."
          showUpdated={false}
        >
          <LegalCallout>
            <p className="text-[10px] tracking-[0.24em] text-[var(--gold)]/75 uppercase">
              Genel iletişim
            </p>
            <a
              href={`mailto:${SITE.email}`}
              className="font-display mt-2 inline-block break-all text-[clamp(1.55rem,6vw,2.4rem)] text-white transition-colors hover:text-[var(--gold)]"
            >
              {SITE.email}
            </a>
          </LegalCallout>

          <LegalSection title="Hangi konularda yazabilirsiniz?">
            <ul>
              <li>
                <strong>İçerik düzeltmesi:</strong> Sayfa bağlantısı, hatalı bölüm ve mümkünse
                doğrulayıcı kaynakla birlikte.
              </li>
              <li>
                <strong>Rota ve içerik önerisi:</strong> Şehir, konu ve okuyucuya sağlayacağı
                faydayı belirterek.
              </li>
              <li>
                <strong>İş birliği ve basın:</strong> Marka/kurum bilgisi, kapsam ve iletişim
                kişisiyle birlikte.
              </li>
              <li>
                <strong>Gizlilik ve KVKK talepleri:</strong> Talebin kapsamını ve ilgili iletişim
                bilgisini belirterek.
              </li>
            </ul>
          </LegalSection>

          <LegalSection title="Mesaj göndermeden önce">
            <p>
              Wangoh bir seyahat acentesi veya rezervasyon platformu değildir. Uçuş, otel,
              restoran ya da vize başvurusu adına rezervasyon yapmaz; bu işlemlerle ilgili ödeme
              veya kimlik belgesi talep etmez. E-posta ile gereksiz özel nitelikli kişisel veri,
              parola, ödeme kartı bilgisi veya kimlik belgesi göndermeyin.
            </p>
            <p>
              Mesajınızın değerlendirilmesi için adınız, e-posta adresiniz, mesaj içeriğiniz ve
              gönderdiğiniz ekler işlenebilir. Ayrıntılar için{" "}
              <Link href="/gizlilik-politikasi">Gizlilik Politikası ve KVKK Aydınlatma Metni</Link>
              &rsquo;ni okuyabilirsiniz.
            </p>
          </LegalSection>

          <LegalSection title="Editoryal düzeltmeler">
            <p>
              Bildirimleri önemseriz; ancak her önerinin yayımlanacağı veya belirli bir sürede
              yanıtlanacağı garanti edilmez. Güvenlik, vize, sağlık ve resmî ulaşım bilgileri için
              ilgili kamu kurumunun güncel açıklaması esas alınır.
            </p>
          </LegalSection>
        </LegalPage>
      )}
    </>
  );
}

