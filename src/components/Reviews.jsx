import { motion } from 'framer-motion'
import { FaStar, FaQuoteLeft } from 'react-icons/fa'
import { SiGoogle } from 'react-icons/si'
import { siteConfig } from '../siteConfig'

export default function Reviews() {
  return (
    <section
      id="resenas"
      className="py-20 relative overflow-hidden isolate"
      style={{ WebkitTransform: 'translateZ(0)' }}
    >
      {/* Background image with overlay */}
      <div
        className="absolute inset-0 bg-cover bg-center bg-no-repeat"
        style={{ backgroundImage: `url(${siteConfig.images.warehouse})` }}
      />
      <div className="absolute inset-0 bg-[#3D2010]/88" />

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6">
        {/* Header */}
        <div className="text-center mb-14">
          <motion.span
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5 }}
            className="text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase"
          >
            Lo que dicen de nosotros
          </motion.span>
          <motion.h2
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="font-['Libre_Baskerville'] text-4xl lg:text-5xl font-bold text-white mt-3 mb-4"
          >
            Reseñas de Clientes
          </motion.h2>

          {/* Rating badge */}
          <motion.div
            initial={{ opacity: 0, scale: 0.9 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="inline-flex items-center gap-3 bg-white/10 backdrop-blur-sm border border-white/20 rounded-full px-6 py-3 mt-4"
          >
            <SiGoogle className="text-white text-lg" />
            <div className="flex gap-0.5">
              {[...Array(5)].map((_, i) => (
                <FaStar key={i} className="text-[#D4B896]" />
              ))}
            </div>
            <span className="text-white font-['Libre_Baskerville'] font-bold text-xl">5.0</span>
            <span className="text-white/70 font-['Source_Sans_3'] text-sm">en Google</span>
          </motion.div>
        </div>

        {/* Review cards */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {siteConfig.reviews.map((review, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.12 }}
              className="bg-[#FAF7F2] rounded-3xl p-6 relative"
            >
              {/* Big quote mark */}
              <FaQuoteLeft className="text-[#D4B896] opacity-40 text-4xl absolute top-4 right-4" />

              {/* Stars */}
              <div className="flex gap-0.5 mb-4">
                {[...Array(review.stars)].map((_, j) => (
                  <FaStar key={j} className="text-[#D4B896] text-sm" />
                ))}
              </div>

              {/* Review text */}
              <p className="font-['Libre_Baskerville'] italic text-[#2C1A0E] text-base leading-relaxed mb-5">
                &ldquo;{review.text}&rdquo;
              </p>

              {/* Reviewer */}
              <div className="flex items-center gap-3 pt-4 border-t border-[#D4B896]/30">
                <div className="w-10 h-10 rounded-full bg-[#7B4F2E] flex items-center justify-center flex-shrink-0">
                  <span className="text-[#D4B896] font-['Libre_Baskerville'] font-bold text-sm">
                    {review.name.charAt(0)}
                  </span>
                </div>
                <div>
                  <div className="font-['Source_Sans_3'] font-bold text-[#2C1A0E] text-sm">{review.name}</div>
                  {review.badge && (
                    <div className="text-[#8C6E56] text-xs font-['Source_Sans_3']">{review.badge}</div>
                  )}
                  <div className="flex items-center gap-1 mt-0.5">
                    <SiGoogle className="text-[#4285F4] text-xs" />
                    <span className="text-[#8C6E56] text-xs font-['Source_Sans_3']">Google</span>
                  </div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
