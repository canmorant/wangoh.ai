import { Link } from "@/i18n/navigation";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";
import { SITE } from "@/lib/site";

/** Hakkımızda sayfasının Fransızca metni. */
export default function AboutFr() {
  return (
    <LegalPage
      lang="fr"
      eyebrow="Publication indépendante sur les voyages"
      title="À propos de nous"
      summary="Wangoh est né d’une envie : raconter les villes sans les réduire à une liste de sites à visiter. Nos guides réunissent les conseils pratiques pour préparer votre voyage, l’atmosphère des quartiers et l’histoire de la cuisine locale."
      showUpdated={false}
    >
      <LegalSection title="Pourquoi Wangoh ?">
        <p>
          Préparer un voyage peut vite conduire à ouvrir des dizaines d’onglets. Wangoh rassemble itinéraires, conseils de transport, quartiers à découvrir, spécialités locales et suggestions adaptées à différents régimes alimentaires. Nous vous aidons à faire vos choix sans vendre de circuits ni proposer de réservations. Wangoh n’est pas une agence de voyages.
        </p>
      </LegalSection>

      <LegalSection title="Ce que nous publions">
        <ul>
          <li>Guides de voyage complets par pays et ville,</li>
          <li>des idées d’itinéraires quotidiens et des notes de planification axées sur le voisinage,</li>
          <li>Informations pratiques sur les transports, le budget, les saisons et le rythme des voyages,</li>
          <li>Des suggestions clairement catégorisées pour les besoins alimentaires végétaliens, halaux et autres,</li>
          <li>Quizzes et outils de découverte qui rendent les voyages plus amusants.</li>
        </ul>
      </LegalSection>

      <LegalSection title="Nos principes rédactionnels">
        <p>
          Nous mettons tout d’abord l’utilité au lecteur. Nous voulons présenter le contenu de manière claire, originale et utilisable, et donner des informations qui peuvent changer, comme les prix, les heures d’ouverture, les visas et les transports, avec des dates et un contexte dans la mesure du possible.
        </p>
        <p>
          Restaurants, entreprises et attractions peuvent fermer, déplacer ou changer leurs services au fil du temps. Pour des plans importants et des exigences alimentaires spéciales, nous vous recommandons donc de confirmer directement avec l’entreprise ou l’organisme officiel concerné avant votre visite.
        </p>
      </LegalSection>

      <LegalSection title="Indépendance, publicité et partenariats">
        <p>
          Les annonces sélectionnées par les systèmes publicitaires ne représentent pas notre opinion éditoriale. Si des partenariats payants ou des contenus sponsorisés sont publiés, ils seront clairement étiquetés afin que les lecteurs puissent facilement les reconnaître. Une relation commerciale n’est pas une garantie d’une critique positive.
        </p>
        <LegalCallout>
          Si vous remarquez une erreur factuelle, des informations obsolètes ou un problème avec une source, vous pouvez nous écrire avec le sujet et un lien vers la page.
        </LegalCallout>
      </LegalSection>

      <LegalSection title="Contactez-nous">
        <p>
          Pour les demandes de correction, les suggestions rédactionnelles, les partenariats et les questions générales, vous pouvez utiliser <a href={`mailto:${SITE.email}`}>{SITE.email}</a>. Pour savoir comment les données à caractère personnel sont traitées, veuillez lire la{" "}
          <Link href="/gizlilik-politikasi">Politique de confidentialité et avis KVKK</Link>.
        </p>
      </LegalSection>
    </LegalPage>
  );
}
