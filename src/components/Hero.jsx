import { motion } from 'framer-motion'
import { FaWhatsapp, FaPhone, FaStar } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

export default function Hero() {
  return (
    <section
      id="inicio"
      className="relative min-h-[100dvh] flex items-center overflow-hidden isolate"
      style={{ WebkitTransform: 'translateZ(0)' }}
    >
      {/* Background image */}
      <div
        className="absolute inset-0 bg-cover bg-center bg-no-repeat"
        style={{ backgroundImage: `url(${siteConfig.images.hero})` }}
      />
      {/* Gradient overlays */}
      <div className="absolute inset-0 bg-gradient-to-r from-[#2C1A0E]/90 via-[#3D2010]/75 to-[#2C1A0E]/40" />
      <div className="absolute inset-0 bg-gradient-to-t from-[#2C1A0E]/80 via-transparent to-transparent" />

      {/* Decorative texture overlay */}
      <div
        className="absolute inset-0 opacity-10"
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23D4B896' fill-opacity='0.4'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
        }}
      />

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 pt-28 pb-20">
        <div className="max-w-3xl">
          {/* Badge */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="inline-flex items-center gap-2 bg-[#D4B896]/20 backdrop-blur-sm border border-[#D4B896]/30 rounded-full px-4 py-2 mb-6"
          >
            <div className="flex gap-0.5">
              {[...Array(5)].map((_, i) => (
                <FaStar key={i} className="text-[#D4B896] text-xs" />
              ))}
            </div>
            <span className="text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold">
              Calificación perfecta 5.0 en Google
            </span>
          </motion.div>

          {/* Main heading */}
          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="font-['Libre_Baskerville'] text-5xl sm:text-6xl lg:text-7xl font-bold text-white leading-tight mb-4"
          >
            Tu mudanza,
            <br />
            <em className="text-[#D4B896] not-italic">en las mejores</em>
            <br />
            manos.
          </motion.h1>

          {/* Subtitle */}
          <motion.p
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="text-white/80 text-lg sm:text-xl font-['Source_Sans_3'] leading-relaxed mb-8 max-w-xl"
          >
            Mudanzas residenciales, acarreos y mini depósitos en toda Panamá.
            Trato humano, instalaciones impecables, comunicación activa.
          </motion.p>

          {/* CTA Buttons */}
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.3 }}
            className="flex flex-col sm:flex-row gap-4"
          >
            <a
              href={siteConfig.whatsapp}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center justify-center gap-3 bg-[#25D366] hover:bg-[#1DB954] text-white px-8 py-4 rounded-full text-lg font-['Source_Sans_3'] font-bold shadow-lg hover:shadow-xl transition-all duration-200 hover:-translate-y-0.5"
            >
              <FaWhatsapp size={22} />
              Cotizar por WhatsApp
            </a>
            <a
              href={`tel:${siteConfig.phoneClean}`}
              className="flex items-center justify-center gap-3 bg-white/10 hover:bg-white/20 backdrop-blur-sm border border-white/30 text-white px-8 py-4 rounded-full text-lg font-['Source_Sans_3'] font-semibold transition-all duration-200"
            >
              <FaPhone size={18} />
              {siteConfig.phone}
            </a>
          </motion.div>
        </div>
      </div>

      {/* Bottom wave */}
      <div className="absolute bottom-0 left-0 right-0">
        <svg viewBox="0 0 1440 80" fill="none" xmlns="http://www.w3.org/2000/svg" className="w-full">
          <path d="M0 40C240 80 480 0 720 40C960 80 1200 0 1440 40V80H0V40Z" fill="#3D2010" />
        </svg>
      </div>
    </section>
  )
}
