export default function ProductCard({ name, onSelect, children }) {
  return (
    <article className="reveal flex min-w-0 flex-col">
      <button
        type="button"
        onClick={onSelect}
        aria-label={`View ${name}`}
        className="group flex aspect-[5/6] cursor-pointer items-center justify-center overflow-hidden p-6 transition-[translate,box-shadow] duration-300 motion-safe:hover:-translate-y-1 hover:shadow-lg hover:shadow-ink/10 focus-visible:outline-3 focus-visible:-outline-offset-3 focus-visible:outline-ink sm:p-8 dark:focus-visible:outline-snow bg-ink/5 dark:bg-snow/5"
      >
        {children}
      </button>
      <h3 className="mt-3 text-xs font-bold tracking-wide uppercase">{name}</h3>
    </article>
  )
}
