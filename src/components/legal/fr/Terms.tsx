import { Link } from "@/i18n/navigation";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";
import { SITE } from "@/lib/site";

/** Kullanım koşullarının Fransızca metni. */
export default function TermsFr() {
  return (
    <LegalPage
      lang="fr"
      eyebrow="Conditions d’utilisation du site"
      title="Conditions d’utilisation"
      summary="En utilisant wangoh.com, vous reconnaissez avoir pris connaissance des conditions ci-dessous. Elles ne limitent pas les droits que vous confèrent les dispositions impératives de la loi."
    >
      <LegalCallout>
        Wangoh n’est pas une agence de voyage, une plate-forme de réservation ou une autorité officielle. Le contenu sur le site est destiné à l’information générale et l’inspiration de voyage.
      </LegalCallout>

      <LegalSection title="1. Portée du service">
        <p>
          Wangoh offre du contenu éditorial et des outils de découverte sur les destinations, les itinéraires, les transports, les quartiers où séjourner, la nourriture et les boissons, et les expériences de voyage.
        </p>
      </LegalSection>

      <LegalSection title="2. Exactitude des renseignements et responsabilité personnelle">
        <p>
          Des précautions raisonnables sont prises pour rendre le contenu précis et utile; cependant, les prix, les heures d’ouverture, les horaires de transport, les exigences d’entrée, les règles de visa, les conditions de santé/sécurité et les informations commerciales peuvent changer rapidement.
        </p>
        <p>
          Avant de prendre une décision de voyage, d’acheter quoi que ce soit ou de s’appuyer sur des informations pour des besoins alimentaires/accessibilité spéciaux, il incombe à l’utilisateur de vérifier les informations auprès de la compagnie aérienne, des entreprises, du consulat, de l’autorité publique ou d’une autre source principale.
        </p>
      </LegalSection>

      <LegalSection title="3. Sites et services externes">
        <p>
          Le site peut contenir des liens vers des cartes, des institutions officielles, des restaurants, des sources d’images ou d’autres sites tiers. Ces liens sont fournis pour plus de commodité; ils ne signifient pas que nous avalisons le contenu, la sécurité, les prix ou les pratiques de confidentialité de la partie concernée.
        </p>
      </LegalSection>

      <LegalSection title="4. Propriété intellectuelle et utilisation autorisée">
        <p>
          Les droits sur les textes, la mise en page originale, les éléments de marque, les logiciels et les compilations préparés par Wangoh appartiennent à Wangoh ou aux titulaires de droits concernés. De courtes citations peuvent être faites pour un usage personnel non commercial, citant la source et incluant un lien.
        </p>
        <p>
          Les images et les marques de tiers sont soumises à leurs propres licences et conditions d’utilisation. <a href={`mailto:${SITE.email}`}>{SITE.email}</a>{" "}
          avec le lien de page pertinent et les informations expliquant le droit.
        </p>
      </LegalSection>

      <LegalSection title="5. Utilisation acceptable">
        <p>Lorsque vous utilisez le site, ne pas :</p>
        <ul>
          <li>Essayez de nuire au site, à ses serveurs ou à d’autres utilisateurs,</li>
          <li>Mesures de sécurité circumvent, obtenir un accès non autorisé ou envoyer un code malveillant,</li>
          <li>Dire faussement agir pour le compte de Wangoh,</li>
          <li>Infraction au droit d’auteur, à la marque, à la vie privée ou à d’autres droits de tiers,</li>
          <li>Utilisez le site pour des activités illégales.</li>
        </ul>
      </LegalSection>

      <LegalSection title="6. Publicité et contenu commercial">
        <p>
          Le site peut afficher des annonces via des systèmes tiers tels que Google AdSense. Les annonces peuvent être déterminées par les systèmes d’appel d’offres et de ciblage des annonceurs et ne sont pas la recommandation éditoriale de Wangoh.
        </p>
        <p>
          Les <Link href="/gizlilik-politikasi">Politique de confidentialité</Link> et les{" "}
          <Link href="/cerez-politikasi">Politique relative aux cookies</Link> s’appliquent à l’utilisation des données par les technologies de publicité.
        </p>
      </LegalSection>

      <LegalSection title="7. Limitation de responsabilité">
        <p>
          Sous réserve de règles légales obligatoires, Wangoh ne peut être tenu pour responsable des dommages indirects résultant de changements de services tiers, des décisions que les utilisateurs prennent sans vérification, des actions de sites liés, des problèmes d’appareil/de connexion ou des interruptions indépendantes de son contrôle. Cette disposition n’élimine pas les responsabilités qui ne peuvent être limitées par la loi.
        </p>
      </LegalSection>

      <LegalSection title="8. Vie privée">
        <p>
          Le traitement des données à caractère personnel est soumis{" "}
          <Link href="/gizlilik-politikasi">Politique de confidentialité et avis KVKK</Link>. Lors de l’envoi d’un courriel, ne partagez pas des catégories de données, de mots de passe ou de détails de paiement inutiles.
        </p>
      </LegalSection>

      <LegalSection title="9. Changements, accès et loi applicable">
        <p>
          Le contenu du site et ces termes peuvent être mis à jour en fonction des modifications apportées au service ou à la législation. Le texte actuel est publié sur cette page. Le service peut être temporairement suspendu pour maintenance du site, sécurité ou force majeure. Ces termes sont régis par la loi de la République de Türkiye; les droits de consommation et de données personnelles applicables sont réservés.
        </p>
      </LegalSection>

      <LegalSection title="10. Personne-ressource">
        <p>
          Vous pouvez envoyer des questions sur ces termes à <a href={`mailto:${SITE.email}`}>{SITE.email}</a>.
        </p>
      </LegalSection>
    </LegalPage>
  );
}
