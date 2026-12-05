import { FONTS_PATH } from '../constants/seo'
import { useSelectedFont } from '../hooks/useSelectedFont'
import FontModal from './FontModal'
import FontProductArt from './FontProductArt'
import ProductCard from './ProductCard'

export default function ProductGrid({ fonts, bundle, className }) {
  const { selected, openOnClick, clear } = useSelectedFont()

  return (
    <>
      <div className={`mt-6 grid gap-x-4 gap-y-8 ${className}`}>
        {fonts.map((font) => (
          <ProductCard
            key={font.slug}
            name={font.family}
            href={`${FONTS_PATH}/${font.slug}`}
            onOpen={openOnClick(font)}
          >
            <FontProductArt slug={font.slug} />
          </ProductCard>
        ))}
      </div>
      {selected && <FontModal key={selected.slug} font={selected} bundle={bundle} onClose={clear} />}
    </>
  )
}
