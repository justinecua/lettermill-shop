import { useState } from 'react'
import { ALL_CATEGORIES } from '../constants/categories'
import { PAGE_SIZE } from '../constants/shop'
import { filterFonts } from '../utils/filterFonts'

export function useCatalog(fonts) {
  const [query, setQuery] = useState('')
  const [category, setCategory] = useState(ALL_CATEGORIES)
  const [limit, setLimit] = useState(PAGE_SIZE)
  const matches = filterFonts(fonts ?? [], query, category)

  const handleQuery = ({ target }) => {
    setQuery(target.value)
    setLimit(PAGE_SIZE)
  }

  const chooseCategory = (key) => {
    setCategory(key)
    setLimit(PAGE_SIZE)
  }

  return {
    query,
    handleQuery,
    category,
    chooseCategory,
    shown: matches.slice(0, limit),
    total: matches.length,
    hasMore: matches.length > limit,
    showMore: () => setLimit((current) => current + PAGE_SIZE),
  }
}
