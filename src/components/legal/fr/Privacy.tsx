import { Link } from "@/i18n/navigation";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";
import { SITE } from "@/lib/site";

/** Gizlilik politikası ve KVKK aydınlatma metninin Fransızca metni. */
export default function PrivacyFr() {
  return (
    <LegalPage
      lang="fr"
      eyebrow="Protection des données à caractère personnel"
      title="Politique de confidentialité et avis KVKK"
      summary="Cet avis explique quand, à quelles fins et sur quelles bases légales les données appartenant aux visiteurs de wangoh.com et aux personnes qui nous contactent sont traitées."
    >
      <LegalCallout>
        <strong>Contrôleur de données :</strong> Le propriétaire et exploitant du site Wangoh (Wangoh)
        <br />
        <strong>Personne à contacter:</strong>{" "}
        <a href={`mailto:${SITE.email}`} className="text-[var(--gold)]/90">
          {SITE.email}
        </a>
      </LegalCallout>

      <LegalSection title="1. Portée">
        <p>
          Cet avis couvre le traitement des données personnelles qui peuvent avoir lieu lorsque vous visitez le site, utilisez des liens externes sur le site ou contactez Wangoh par email. Wangoh n’utilise pas un système d’adhésion, des comptes utilisateurs, des paiements en ligne ou un formulaire de contact.
        </p>
      </LegalSection>

      <LegalSection title="2. Catégories de données traitées">
        <ul>
          <li>
            <strong>Coordonnées:</strong> lorsque vous nous envoyez un courriel, votre adresse e-mail, votre nom ou signature, le contenu de votre message et tous les fichiers que vous attachez sciemment.
          </li>
          <li>
            <strong>Sécurité des transactions et dossiers techniques :</strong> Adresse IP, temps de demande, page demandée, informations sur le navigateur/appareil, erreurs et signaux de sécurité que les fournisseurs d’hébergement et de sécurité peuvent traiter dans les journaux de serveurs/cDN.
          </li>
          <li>
            <strong>Statistiques d’utilisation anonymes :</strong> Les informations agrégées telles que pages visitées, source de référence, pays approximatif, appareil, système d’exploitation et type de navigateur peuvent être mesurées avec Vercel Web Analytics. Cette mesure n’utilise pas de cookies et ne crée pas de profil utilisateur qui vous identifie directement dans les rapports.
          </li>
          <li>
            <strong>Données Google Analytics (uniquement avec votre consentement):</strong> Si vous donnez votre consentement analytique, Google Analytics traite les pages consultées, les interactions sur place, l’emplacement approximatif, et les informations sur les appareils et les navigateurs ainsi que les identifiants de cookies.
          </li>
          <li>
            <strong>Consentement :</strong> votre choix de cookies et la date à laquelle vous l’avez fait sont conservés seulement dans le stockage local de votre navigateur et ne sont pas envoyés aux serveurs de Wangoh.
          </li>
          <li>
            <strong>Données du jeu sur l’appareil:</strong> votre score, niveau, stries et les drapeaux appris dans le jeu de drapeau sont conservés seulement dans le stockage local de votre navigateur. Ce disque n’est pas envoyé aux serveurs de Wangoh.
          </li>
          <li>
            <strong>Emplacement approximatif (animation de vol et cartes d’itinéraire):</strong> Pour le point de départ de l’animation de vol et des cartes d’itinéraire sur la page d’accueil, la ville approximative et les coordonnées que notre fournisseur d’hébergement Vercel dérive de votre adresse IP sont envoyées à votre navigateur. Wangoh ne stocke pas ces informations ou ne les lie pas à un profil d’utilisateur; elle est conservée uniquement pour cette session dans la session de votre navigateur. Si vous choisissez la ville de départ vous-même, votre choix est stocké dans localStorage.
          </li>
          <li>
            <strong>Données sur la publicité et le consentement :</strong> via Google AdSense, les cookies/identificateurs similaires, les signaux de consentement et les interactions publicitaires peuvent être traités par Google, selon votre choix de consentement et les règles dans votre région.
          </li>
        </ul>
        <p>
          Wangoh ne vous demande pas de catégories spéciales de données personnelles. Nous vous demandons de ne pas envoyer ces informations par e-mail.
        </p>
      </LegalSection>

      <LegalSection title="3. Finalités du traitement">
        <ul>
          <li>Réponse aux demandes de contact et examen des corrections rédactionnelles,</li>
          <li>Fournir le site de manière sûre, rapide et accessible; corriger les erreurs,</li>
          <li>
            Comprendre, à travers des statistiques agrégées, qui guide les gens trouvent utile (avec Google Analytics, seulement avec votre consentement),
          </li>
          <li>prévenir les abus, les incidents d’accès non autorisés et les incidents de sécurité,</li>
          <li>S’acquitter des obligations légales et établir, exercer ou protéger des droits,</li>
          <li>Servir les annonces et gérer les dossiers de consentement lorsqu’il y a un choix/consentement explicite.</li>
        </ul>
      </LegalSection>

      <LegalSection title="4. Méthodes de collecte et motifs juridiques">
        <p>
          Les données peuvent être collectées par voie électronique : directement auprès de vous par e-mail, automatiquement par le biais de demandes techniques envoyées au site, via le stockage sur les appareils, via Google Analytics si vous y consentez, ou via les technologies de publicité/consentement de Google.
        </p>
        <p>
          Selon leur nature, les activités de traitement reposent sur les conditions énoncées à l’article 5 de la loi turque no 6698 sur la protection des données à caractère personnel (KVKK):{" "}
          <strong>obligation juridique</strong>,{" "}
          <strong>établissant, exerçant ou protégeant un droit</strong> et, pourvu que vos droits fondamentaux ne soient pas lésés, <strong>Intérêt légitime</strong>. Lorsque la loi ou les règles de la région concernée exigent un consentement explicite, la publicité et les activités de stockage non essentielles ne sont effectuées que sur la base de votre choix séparé et éclairé. L’utilisation de cookies pour Google Analytics et de publicités personnalisées repose sur votre <strong>consentement explicite</strong>, que vous pouvez retirer à tout moment via le lien «Paramètres des cookies» en bas de la page.
        </p>
      </LegalSection>

      <LegalSection title="5. Groupes de destinataires auxquels des données peuvent être transférées">
        <p>Les données ne peuvent être partagées avec les groupes suivants que dans la mesure nécessaire aux fins pertinentes:</p>
        <ul>
          <li>Hébergement, CDN, fournisseurs d’infrastructures techniques et de sécurité (comme Vercel),</li>
          <li>les fournisseurs de services d’hébergement et de communication par courrier électronique,</li>
          <li>
            Fournisseurs de contenu / CDN dont les ressources sont demandées dans le navigateur seulement lorsque nécessaire (par exemple Unsplash, Wikimedia ou jsDelivr),
          </li>
          <li>Google (Google Analytics), lorsque vous donnez votre consentement analytique,</li>
          <li>
            Google (AdSense) et les fournisseurs de technologie publicitaire concernés, selon votre choix de consentement,
          </li>
          <li>Autorités publiques, organes judiciaires et conseillers juridiques autorisés par la loi.</li>
        </ul>
        <p>
          Certains prestataires de services techniques peuvent être situés à l’étranger ou traiter des données sur les infrastructures à l’étranger, ce transfert étant limité dans le cadre des mécanismes de transfert et des garanties prévus par la loi applicable.
        </p>
      </LegalSection>

      <LegalSection title="6. Périodes de conservation">
        <p>
          Les dossiers de contact sont conservés aussi longtemps que nécessaire pour résoudre la demande et suivre les litiges; les journaux techniques sont conservés pendant la période limitée requise par les paramètres de sécurité, de correction des erreurs et de fournisseur. Lorsque l’obligation légale prend fin et qu’il n’y a plus de finalité pour le traitement, les données sont supprimées, détruites ou anonymisées.
        </p>
        <p>
          Les cookies Google Analytics restent dans votre navigateur pendant jusqu’à 2 ans et sont supprimés si vous retirez votre consentement analytique. Les périodes de conservation des technologies publicitaires peuvent varier selon votre choix de consentement et la politique du fournisseur concerné.
        </p>
      </LegalSection>

      <LegalSection title="7. Sécurité des données">
        <p>
          Le site est desservi par HTTPS ; des limites d’accès administratives et techniques, des en-têtes de sécurité et des composants logiciels à jour sont utilisés. Néanmoins, n’oubliez pas qu’aucune méthode de transmission sur Internet ne peut fournir une sécurité absolue. Si vous remarquez quelque chose de suspect, vous pouvez nous le faire savoir.
        </p>
      </LegalSection>

      <LegalSection title="8. Vos droits en vertu du KVKK">
        <p>En vertu de l’article 11 de la loi no 6698, lorsque les conditions sont remplies, vous avez le droit:</p>
        <ul>
          <li>Découvrez si vos données personnelles sont en cours de traitement,</li>
          <li>Demander des informations à ce sujet si elle a été traitée,</li>
          <li>Apprenez le but du traitement et si celui-ci est utilisé conformément à ce but,</li>
          <li>Connaître les tiers en Turquie ou à l’étranger auxquels elle a été transférée,</li>
          <li>Demander que les données incomplètes ou traitées de manière inexacte soient corrigées,</li>
          <li>Demander qu’il soit supprimé ou détruit dans les conditions prévues par la loi,</li>
          <li>Demander que les corrections/suppressions soient notifiées à ceux à qui les données ont été transmises,</li>
          <li>Objection à un résultat contre vous résultant d’une analyse automatisée,</li>
          <li>Demande d’indemnisation si vous subissez un dommage en raison d’un traitement illégal.</li>
        </ul>
        <p>
          Vous pouvez envoyer votre demande à <a href={`mailto:${SITE.email}`}>{SITE.email}</a>. Des renseignements supplémentaires raisonnables peuvent être demandés pour vérifier que la demande est la vôtre et pour donner une réponse exacte. Les demandes sont évaluées dans les procédures et les délais prévus par la loi applicable.
        </p>
      </LegalSection>

      <LegalSection title="9. Vie privée des enfants">
        <p>
          Le site n’est pas un service spécifiquement destiné aux enfants et n’a pas l’intention de collecter sciemment des données personnelles auprès des enfants. Si vous croyez que les données d’un enfant ont été partagées sans autorisation, vous pouvez nous contacter afin que la suppression puisse être envisagée.
        </p>
      </LegalSection>

      <LegalSection title="10. Liens externes et changements de politiques">
        <p>
          Wangoh n’est pas responsable des pratiques de confidentialité de ces sites; nous recommandons de revoir leurs politiques avant d’ouvrir un lien. Cet avis peut être mis à jour lorsque les services ou la législation changent; la version actuelle est publiée sur cette page.
        </p>
        <p>
          Pour plus d’informations sur les technologies de stockage et de publicité des appareils, veuillez consulter le <Link href="/cerez-politikasi">Politique relative aux cookies</Link>.
        </p>
      </LegalSection>
    </LegalPage>
  );
}
