import { Link } from "@/i18n/navigation";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";
import { SITE } from "@/lib/site";

/** İletişim sayfasının Fransızca metni. */
export default function ContactFr() {
  return (
    <LegalPage
      lang="fr"
      eyebrow="Écrivez-nous"
      title="Coordonnées"
      summary="Une erreur dans un guide ou une idée d’itinéraire ? Précisez la page concernée et le contexte dans votre message pour nous aider à vous répondre rapidement."
      showUpdated={false}
    >
      <LegalCallout>
        <p className="text-[10px] tracking-[0.24em] text-[var(--gold)]/75 uppercase">
          Demandes de renseignements générales
        </p>
        <a
          href={`mailto:${SITE.email}`}
          className="font-display mt-2 inline-block break-all text-[clamp(1.55rem,6vw,2.4rem)] text-white transition-colors hover:text-[var(--gold)]"
        >
          {SITE.email}
        </a>
      </LegalCallout>

      <LegalSection title="Pour quels sujets nous contacter ?">
        <ul>
          <li>
            <strong>Corrections de contenu :</strong> avec le lien de page, la section incorrecte et, si possible, une source qui la vérifie.
          </li>
          <li>
            <strong>Suggestions d’itinéraire et de contenu :</strong> indiquer la ville, le sujet et comment il aiderait les lecteurs.
          </li>
          <li>
            <strong>Partenariats et presse :</strong> avec les détails de la marque/organisation, le champ d’application et une personne de contact.
          </li>
          <li>
            <strong>Demande de confidentialité et de KVKK:</strong> indiquant le champ d’application de la demande et les coordonnées correspondantes.
          </li>
        </ul>
      </LegalSection>

      <LegalSection title="Avant d’envoyer un message">
        <p>
          Wangoh n’est pas une agence de voyage ou une plate-forme de réservation. Il ne fait pas de réservations pour les vols, hôtels, restaurants ou demandes de visa, et il ne demande pas de paiement ou de documents d’identité en relation avec eux. Ne pas envoyer des catégories spéciales inutiles de données personnelles, mots de passe, détails de carte de paiement ou documents d’identité par email.
        </p>
        <p>
          Pour examiner votre message, votre nom, votre adresse e-mail, le contenu du message et toutes les pièces jointes que vous envoyez peuvent être traités.{" "}
          <Link href="/gizlilik-politikasi">Politique de confidentialité et avis KVKK</Link>.
        </p>
      </LegalSection>

      <LegalSection title="Corrections rédactionnelles">
        <p>
          Nous prenons les rapports au sérieux; cependant, nous ne pouvons garantir que chaque suggestion sera publiée ou répondue dans un délai précis. Pour les informations sur la sécurité, le visa, la santé et le transport officiel, la déclaration actuelle de l’autorité publique compétente a priorité.
        </p>
      </LegalSection>
    </LegalPage>
  );
}
