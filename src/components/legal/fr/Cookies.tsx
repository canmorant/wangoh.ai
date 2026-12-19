import { Link } from "@/i18n/navigation";
import LegalPage, { LegalCallout, LegalSection } from "@/components/legal/LegalPage";

/** Çerez politikasının Fransızca metni. */
export default function CookiesFr() {
  return (
    <LegalPage
      lang="fr"
      eyebrow="Stockage et préférences du navigateur"
      title="Politique relative aux cookies"
      summary="Cette politique décrit les cookies et les technologies de stockage similaires utilisés sur wangoh.com, leurs finalités, leur durée de conservation et les moyens de les gérer."
    >
      <LegalCallout>
        Nous utilisons des cookies analytiques et publicitaires uniquement avec votre permission. Google Analytics n’est pas chargé du tout sauf si vous autorisez l’analyse, et les cookies publicitaires dépendent également de votre consentement. Nous demandons votre choix lors de votre première visite, et vous pouvez le modifier à tout moment via le lien «Cookie settings» au bas de la page.
      </LegalCallout>

      <LegalSection title="1. Qu’est-ce que les cookies et les technologies similaires?">
        <p>
          Un cookie est un petit élément de données qu’un site Web enregistre dans votre navigateur. Des technologies similaires comme localStorage peuvent également stocker des préférences ou des informations de fonctionnalités sur votre appareil. Ces technologies peuvent être utilisées à des fins différentes, telles que les fonctions essentielles, les préférences de l’utilisateur, la mesure des performances ou la publicité.
        </p>
      </LegalSection>

      <LegalSection title="2. Ce que Wangoh stocke actuellement sur votre appareil">
        <div className="legal-table-wrap">
          <table>
            <thead>
              <tr>
                <th>Dénomination</th>
                <th>Technologie/type</th>
                <th>Objet</th>
                <th>Durée</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>wangoh.consent</td>
                <td>Première partie localStorage / nécessaire</td>
                <td>Se souvenir de votre choix de cookie et de consentement et quand vous l’avez fait</td>
                <td>6 mois, puis on te demande de nouveau</td>
              </tr>
              <tr>
                <td>wangoh.flaggame.v2</td>
                <td>First-party localStorage / fonctionnel</td>
                <td>Se souvenir de votre score, niveau, stries et les drapeaux appris dans le jeu de drapeau</td>
                <td>Jusqu’à ce que les données du navigateur soient effacées</td>
              </tr>
              <tr>
                <td>wangoh.distancegame.v2</td>
                <td>First-party localStorage / fonctionnel</td>
                <td>
                  Souvenez-vous de votre meilleur résultat, jeux joués, moyenne, résultats Daily Tour, strip quotidien et les effets sonores choix dans le jeu «Combien de kilomètres?»
                </td>
                <td>Jusqu’à ce que les données du navigateur soient effacées</td>
              </tr>
              <tr>
                <td>wangoh.mapgame.v1</td>
                <td>First-party localStorage / fonctionnel</td>
                <td>
                  Souvenez-vous de votre meilleur résultat, jeux joués, moyenne, Daily Tour résultats, tous les jours stries et effets sonores choix dans le jeu «Trouver sur la carte»
                </td>
                <td>Jusqu’à ce que les données du navigateur soient effacées</td>
              </tr>
              <tr>
                <td>wangoh.origin</td>
                <td>First-party localStorage / fonctionnel</td>
                <td>
                  Vous vous souvenez de la ville de départ que vous avez choisie pour l’animation de vol et les cartes d’itinéraire. Créée seulement lorsque vous sélectionnez la ville manuellement.
                </td>
                <td>Jusqu’à ce que les données du navigateur soient effacées</td>
              </tr>
              <tr>
                <td>wangoh.origin.detected</td>
                <td>Session de première partieStorage / fonctionnel</td>
                <td>
                  Garder la ville approximative et les coordonnées détectées à partir de votre connexion afin qu’ils ne soient pas demandés à nouveau dans la même session
                </td>
                <td>Jusqu’à ce que l’onglet ou le navigateur soit fermé</td>
              </tr>
              <tr>
                <td>wangoh-shell-v1, wangoh-pages-v1, wangoh-assets-v1</td>
                <td>cache du travailleur de service de première partie (Cache Storage) / fonctionnel</td>
                <td>
                  Stocker les pages et les images que vous visitez sur votre appareil afin qu’elles puissent également s’ouvrir sans connexion Internet
                </td>
                <td>Jusqu’à ce que les données du navigateur soient effacées ou que la version cache soit renouvelée</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p>
          Ces enregistrements ne sont pas envoyés aux serveurs de Wangoh et ne sont pas utilisés pour vous suivre sur d’autres sites Web. Ils sont des préférences sur les appareils liés à votre utilisation de la fonctionnalité pertinente.
        </p>
      </LegalSection>

      <LegalSection title="3. Mesure de fréquentation">
        <p>
          Vercel Web Analytics mesure les pages vues, les sources de référence, le pays approximatif, l’appareil, le système d’exploitation et le type de navigateur comme statistiques agrégées. Cette fonctionnalité n’utilise pas de cookies, ne vous suit pas sur les sites Web et ne donne pas à Wangoh un profil qui identifie directement un visiteur.
        </p>
        <p>
          Google Analytics 4 n’est chargé que lorsque vous donnez votre consentement «Analytics». Il utilise les cookies de première partie ci-dessous pour mesurer les pages consultées, les interactions sur place, l’emplacement approximatif, et les informations sur les appareils et les navigateurs. Si vous retirez votre consentement, Google Analytics arrête immédiatement d’envoyer des données, ces cookies sont supprimés et il n’est pas chargé lors de vos visites ultérieures.
        </p>
        <div className="legal-table-wrap">
          <table>
            <thead>
              <tr>
                <th>Dénomination</th>
                <th>Technologie/type</th>
                <th>Objet</th>
                <th>Durée</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>_ga</td>
                <td>Cookies Google Analytics / Analyse</td>
                <td>Distinguer les visiteurs les uns des autres</td>
                <td>Jusqu’à 2 ans</td>
              </tr>
              <tr>
                <td>_ga_QJSHGD467K</td>
                <td>Cookies Google Analytics / Analyse</td>
                <td>Maintien de l’état de la session</td>
                <td>Jusqu’à 2 ans</td>
              </tr>
            </tbody>
          </table>
        </div>
      </LegalSection>

      <LegalSection title="4. Registres d’hébergement et de sécurité">
        <p>
          Les fournisseurs d’hébergement / CDN tels que Vercel peuvent traiter des journaux techniques tels que l’adresse IP, le temps de demande, l’URL demandée et les informations du navigateur pour garder le site sécurisé et en cours d’exécution. Ces journaux ne sont pas des cookies placés dans votre navigateur par Wangoh; pour plus de détails, voir le{" "}
          <Link href="/gizlilik-politikasi">Politique de confidentialité</Link>.
        </p>
      </LegalSection>

      <LegalSection title="5. Publicité Google AdSense">
        <p>
          Les pages de Wangoh incluent le script publicitaire Google AdSense. Google et les fournisseurs de technologie publicitaire autorisés peuvent utiliser des cookies ou des identifiants similaires pour servir des publicités, limiter la fréquence, prévenir la fraude, mesurer les performances publicitaires et appliquer vos choix de consentement. Google peut changer les noms et la durée de vie des identifiants utilisés au fil du temps.
        </p>
        <ul>
          <li>
            À moins que vous ne donniez votre consentement publicitaire, Google est informé (via le mode Consentement) que le stockage de la publicité est refusé; les annonces non personnalisées ou limitées peuvent être affichées sans cookies publicitaires.
          </li>
          <li>Si vous consentez à la publicité, les annonces peuvent être personnalisées en fonction de vos intérêts.</li>
          <li>
            Les visiteurs de l’Espace économique européen, du Royaume-Uni et de la Suisse reçoivent également un message de consentement à la publicité via la plateforme de gestion du consentement certifiée Google (Google Privacy &amp; messaging).
          </li>
        </ul>
        <p>
          Vous pouvez apprendre comment Google utilise des données publicitaires sur son{" "}
          <a
            href="https://policies.google.com/technologies/partner-sites?hl=en"
            target="_blank"
            rel="noreferrer"
          >
            Comment Google utilise les informations des sites ou des applications qui utilisent ses services
          </a>{" "}
          page.
        </p>
      </LegalSection>

      <LegalSection title="6. Base juridique et gestion des préférences">
        <p>
          Les technologies qui sont strictement nécessaires pour fournir le site en toute sécurité ou pour exécuter une fonctionnalité que vous avez explicitement demandée peuvent s’appuyer sur des motifs juridiques autres que le consentement explicite en vertu de la loi applicable. L’analyse et les cookies publicitaires ne sont utilisés qu’avec votre consentement explicite; sans consentement publicitaire, les publicités sont servies de manière limitée sans cookies publicitaires.
        </p>
        <p>
          Vous pouvez donner votre choix dans la fenêtre de consentement affichée lors de votre première visite, choisir par catégorie avec «Préférences de gestion» et le modifier à tout moment via le lien «Paramètres de cookies» au bas de la page. Votre choix est stocké sur votre appareil pendant 6 mois, après quoi vous êtes demandé à nouveau.
        </p>
      </LegalSection>

      <LegalSection title="7. Suppression et blocage dans votre navigateur">
        <p>
          Vous pouvez afficher, bloquer ou supprimer les cookies et les données du site dans les paramètres de votre navigateur. Pour supprimer votre progression de jeu de drapeau, vous pouvez supprimer les données du site wangoh.com; cela supprime également votre choix de ville de départ, votre enregistrement de consentement et le cache de page hors ligne.
        </p>
        <ul>
          <li>
            <a href="https://support.google.com/chrome/answer/95647?hl=en" target="_blank" rel="noreferrer">
              Paramètres des cookies Google Chrome
            </a>
          </li>
          <li>
            <a href="https://support.apple.com/en-gb/105082" target="_blank" rel="noreferrer">
              Cookies Safari et données du site
            </a>
          </li>
          <li>
            <a
              href="https://support.mozilla.org/en-US/kb/clear-cookies-and-site-data-firefox"
              target="_blank"
              rel="noreferrer"
            >
              Effacement des cookies dans Firefox
            </a>
          </li>
          <li>
            <a href="https://myadcenter.google.com/?hl=en" target="_blank" rel="noreferrer">
              Google My Ad Center (réglages de personnalisation)
            </a>
          </li>
        </ul>
      </LegalSection>

      <LegalSection title="8. Changements et contacts">
        <p>
          Lorsqu’une nouvelle technologie d’analyse, de publicité ou de préférence est ajoutée, ce tableau et le mécanisme de consentement sont mis à jour.{" "}
          <a href="mailto:info@wangoh.com">info@wangoh.com</a>.
        </p>
      </LegalSection>
    </LegalPage>
  );
}
