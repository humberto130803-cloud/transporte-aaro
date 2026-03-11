import { motion } from 'framer-motion'
import { FaWhatsapp, FaPhone } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

export default function CTA() {
  return (
    <section
      className="py-20 relative overflow-hidden isolate"
      style={{ WebkitTransform: 'translateZ(0)' }}
    >
      {/* Background */}
      <div
        className="absolute inset-0 bg-cover bg-center"
        style={{ backgroundImage: `url(${siteConfig.images.truck})` }}
      />
      <div className="absolute inset-0 bg-gradient-to-r from-[#2C1A0E]/95 via-[#3D2010]/90 to-[#2C1A0E]/85" />

      {/* Decorative circles */}
      <div className="absolute top-0 right-0 w-96 h-96 rounded-full bg-[#7B4F2E]/20 blur-3xl -translate-y-1/2 translate-x-1/3" />
      <div className="absolute bottom-0 left-0 w-72 h-72 rounded-full bg-[#6B7C45]/15 blur-3xl translate-y-1/3 -translate-x-1/4" />

      <div className="relative z-10 max-w-4xl mx-auto px-4 sm:px-6 text-center">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
        >
          <span className="text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase">
            ¿Listo para comenzar?
          </span>
          <h2 className="font-['Libre_Baskerville'] text-4xl sm:text-5xl lg:text-6xl font-bold text-white mt-4 mb-6 leading-tight">
            Su mudanza segura
            <br />
            <em className="text-[#D4B896] not-italic">comienza aquí</em>
          </h2>
          <p className="text-white/75 font-['Source_Sans_3'] text-xl leading-relaxed mb-10 max-w-2xl mx-auto">
            Contáctenos hoy mismo para recibir su cotización sin compromiso.
            Le respondemos rápido y coordinamos todo para que usted no tenga que preocuparse.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a
              href={siteConfig.whatsapp}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center justify-center gap-3 bg-[#25D366] hover:bg-[#1DB954] text-white px-10 py-5 rounded-full text-xl font-['Source_Sans_3'] font-bold shadow-2xl hover:shadow-[#25D366]/30 transition-all duration-200 hover:-translate-y-1"
            >
              <FaWhatsapp size={26} />
              Cotizar por WhatsApp
            </a>
            <a
              href={`tel:${siteConfig.phoneClean}`}
              className="inline-flex items-center justify-center gap-3 bg-white/10 hover:bg-white/20 backdrop-blur-sm border border-white/30 text-white px-10 py-5 rounded-full text-xl font-['Source_Sans_3'] font-semibold transition-all duration-200"
            >
              <FaPhone size={20} />
              {siteConfig.phone}
            </a>
          </div>

          <p className="text-white/50 font-['Source_Sans_3'] text-sm mt-6">
            Servicio disponible en toda la República de Panamá
          </p>
        </motion.div>
      </div>
    </section>
  )
}
