import { useState } from 'react'
import ImageUpload from './components/ImageUpload'
import SearchResults from './components/SearchResults'
import LoadingSpinner from './components/LoadingSpinner'
import ErrorMessage from './components/ErrorMessage'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000'

function App() {
  const [uploadedImage, setUploadedImage] = useState(null)
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [minSimilarity, setMinSimilarity] = useState(0)

  const handleSearch = async (imageData, imageUrl) => {
    setLoading(true)
    setError(null)
    setResults([])

    try {
      const response = await fetch(`${API_BASE_URL}/api/search`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          image: imageData,
          imageUrl: imageUrl,
        }),
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Search failed')
      }

      const data = await response.json()
      setResults(data.results || [])
    } catch (err) {
      setError(err.message || 'An error occurred while searching')
      console.error('Search error:', err)
    } finally {
      setLoading(false)
    }
  }

  const filteredResults = results.filter(
    (result) => result.similarity >= minSimilarity
  )

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        <header className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Visual Product Matcher
          </h1>
          <p className="text-gray-600">
            Find visually similar products by uploading an image
          </p>
        </header>

        <div className="max-w-4xl mx-auto">
          <ImageUpload
            onSearch={handleSearch}
            onImageChange={setUploadedImage}
            disabled={loading}
          />

          {error && <ErrorMessage message={error} onClose={() => setError(null)} />}

          {loading && <LoadingSpinner />}

          {uploadedImage && !loading && (
            <div className="mt-6 bg-white rounded-lg shadow-md p-4">
              <h2 className="text-xl font-semibold mb-3">Uploaded Image</h2>
              <div className="flex justify-center">
                <img
                  src={uploadedImage}
                  alt="Uploaded"
                  className="max-w-full h-auto max-h-64 rounded-lg shadow-sm"
                />
              </div>
            </div>
          )}

          {results.length > 0 && !loading && (
            <div className="mt-6">
              <div className="bg-white rounded-lg shadow-md p-4 mb-4">
                <div className="flex flex-col sm:flex-row justify-between items-center gap-4">
                  <h2 className="text-xl font-semibold">
                    Similar Products ({filteredResults.length})
                  </h2>
                  <div className="flex items-center gap-2">
                    <label className="text-sm text-gray-600">
                      Min Similarity:
                    </label>
                    <input
                      type="range"
                      min="0"
                      max="1"
                      step="0.1"
                      value={minSimilarity}
                      onChange={(e) => setMinSimilarity(parseFloat(e.target.value))}
                      className="w-32"
                    />
                    <span className="text-sm font-medium text-gray-700 w-12">
                      {(minSimilarity * 100).toFixed(0)}%
                    </span>
                  </div>
                </div>
              </div>
              <SearchResults results={filteredResults} />
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default App

