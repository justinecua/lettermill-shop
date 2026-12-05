export default function Breadcrumbs({ items }) {
  return (
    <nav aria-label="Breadcrumb">
      <ol className="flex flex-wrap items-center gap-x-2 text-sm text-muted dark:text-snow/60">
        {items.map((item, index) => (
          <li key={item.label} className="flex items-center gap-x-2">
            {index > 0 && <span aria-hidden="true">/</span>}
            {item.href ? (
              <a
                href={item.href}
                className="inline-flex min-h-11 items-center hover:text-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:hover:text-snow dark:focus-visible:outline-snow"
              >
                {item.label}
              </a>
            ) : (
              <span aria-current="page" className="inline-flex min-h-11 items-center font-semibold text-ink dark:text-snow">
                {item.label}
              </span>
            )}
          </li>
        ))}
      </ol>
    </nav>
  )
}
