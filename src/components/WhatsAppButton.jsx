import { motion, AnimatePresence } from 'framer-motion'
import { useState, useEffect } from 'react'
import { FaWhatsapp, FaTimes } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

export default function WhatsAppButton() {
  const [showTooltip, setShowTooltip] = useState(false)

  useEffect(() => {
    const timer = setTimeout(() => setShowTooltip(true), 3000)
    const hideTimer = setTimeout(() => setShowTooltip(false), 8000)
    return () => {
      clearTimeout(timer)
      clearTimeout(hideTimer)
    }
  }, [])

  return (
    <div className="fixed bottom-6 right-6 z-50 flex flex-col items-end gap-2">
      <AnimatePresence>
        {showTooltip && (
          <motion.div
            initial={{ opacity: 0, scale: 0.8, y: 10 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.8, y: 10 }}
            transition={{ duration: 0.3 }}
            className="bg-white rounded-2xl shadow-2xl p-3 pr-8 max-w-[220px] relative"
          >
            <button
              onClick={() => setShowTooltip(false)}
              className="absolute top-2 right-2 text-gray-400 hover:text-gray-600 transition-colors"
            >
              <FaTimes size={12} />
            </button>
            <p className="text-[#2C1A0E] font-['Source_Sans_3'] text-sm font-semibold leading-tight">
              ¡Hola! 👋
            </p>
            <p className="text-[#8C6E56] font-['Source_Sans_3'] text-xs mt-0.5">
              Cotice su mudanza ahora — ¡respondemos rápido!
            </p>
          </motion.div>
        )}
      </AnimatePresence>

      <motion.a
        href={siteConfig.whatsapp}
        target="_blank"
        rel="noopener noreferrer"
        initial={{ scale: 0, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ duration: 0.4, delay: 1, type: 'spring', bounce: 0.5 }}
        whileHover={{ scale: 1.1 }}
        whileTap={{ scale: 0.95 }}
        className="w-16 h-16 bg-[#25D366] hover:bg-[#1DB954] rounded-full flex items-center justify-center shadow-2xl shadow-[#25D366]/40 transition-colors duration-200"
        aria-label="Contactar por WhatsApp"
      >
        <FaWhatsapp className="text-white text-3xl" />
      </motion.a>
    </div>
  )
}
