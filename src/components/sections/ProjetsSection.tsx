import { DeviceFrame } from "@/components/DeviceFrame";
import { ArrowLeft, ArrowUpRight, Clock } from "lucide-react";
import { Link } from "react-router-dom";
import { usePortfolioContent } from "@/hooks/usePortfolioContent";

const ProjetsSection = () => {
  const { content } = usePortfolioContent();
  const projects = content.projects
    .filter((project) => !project.commented)
    .sort((a, b) => a.id === -1 ? -1 : b.id === -1 ? 1 : a.id - b.id);

  return (
    <section className="project-archive">
      <div className="section-shell">
        <Link to="/#projets" className="archive-back"><ArrowLeft /> Retour à la sélection</Link>
        <header className="archive-header">
          <p className="section-index">Archive — {String(projects.length).padStart(2, "0")} projets</p>
          <h1>Des produits pensés<br /><em>jusqu’au détail.</em></h1>
          <p>Applications métier, produits e-commerce et maquettes Figma — une sélection de réalisations en développement et en design UI/UX.</p>
        </header>

        {[
          { id: "design", title: "Maquettes & prototypes", description: "Des interfaces conçues sur Figma, à explorer en prototype interactif.", items: projects.filter((project) => project.kind === "design") },
          { id: "applications", title: "Applications développées", description: "Des applications web et des services conçus et développés.", items: projects.filter((project) => project.kind !== "design") },
        ].filter((group) => group.items.length > 0).map((group) => (
          <section className="project-group" key={group.id} aria-labelledby={`archive-grid-${group.id}`}>
            <header className="project-group-heading"><h2 className="project-group-title" id={`archive-grid-${group.id}`}>{group.title}</h2><p>{group.description}</p></header>
        <div className="archive-grid">
          {group.items.map((project, index) => {
            const hasDemo = project.demo && project.demo !== "#";
            const content = (
              <>
                <div className={`archive-media${project.id === 14 ? " project-media--mobile" : ""}`}>
                  {project.id === -1 && (!project.media[0] || project.media[0].src === "/placeholder.svg") ? (
                    <div className="naatal-cover" aria-hidden="true"><div className="naatal-grid" /><span className="naatal-kicker">Sénégal · Civic technology</span><strong>Naatal<br />vote</strong><div className="naatal-ballot"><span /><span /><span /></div><span className="naatal-domain">Domain-driven<br />by design.</span></div>
                  ) : (
                    project.kind === "design" ? <DeviceFrame src={project.media[0]?.src || "/placeholder.svg"} alt={`Aperçu de ${project.title}`} mobile={project.id === 14} loading={index > 1 ? "lazy" : "eager"} /> : <img src={project.media[0]?.src || "/placeholder.svg"} alt={`Aperçu de ${project.title}`} loading={index > 1 ? "lazy" : "eager"} />
                  )}
                  <span className="archive-count">{String(index + 1).padStart(2, "0")}</span>
                  {hasDemo && <span className="archive-open">{project.kind === "design" ? "Tester le prototype" : "Visiter le produit"} <ArrowUpRight /></span>}
                </div>
                <div className="archive-copy">
                  <div><p>{project.technologies.slice(0, 3).join(" · ")}</p><h2>{project.title}</h2></div>
                  <span><Clock /> {project.duration}</span>
                </div>
                <p className="archive-description">{project.description}</p>
              </>
            );

            return <Link className="archive-card" to={`/projects/${project.id}`} key={project.id}>{content}</Link>;
          })}
        </div>
          </section>
        ))}
      </div>
    </section>
  );
};

export default ProjetsSection;
