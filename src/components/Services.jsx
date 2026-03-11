import { motion } from 'framer-motion'
import { FaHome, FaTruck, FaWarehouse, FaBoxes, FaBox, FaHandshake, FaWhatsapp } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

const iconMap = {
  FaHome: FaHome,
  FaTruck: FaTruck,
  FaWarehouse: FaWarehouse,
  FaBoxes: FaBoxes,
  FaBox: FaBox,
  FaHandshake: FaHandshake,
}

export default function Services() {
  return (
    <section
      id="servicios"
      className="py-20 relative overflow-hidden isolate"
      style={{ WebkitTransform: 'translateZ(0)', background: '#FAF7F2' }}
    >
      {/* Subtle background texture */}
      <div
        className="absolute inset-0 opacity-5"
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='100' height='100' viewBox='0 0 100 100' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M11 18c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm48 25c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm-43-7c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm63 31c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM34 90c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm56-76c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM12 86c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm28-65c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm23-11c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-6 60c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm29 22c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zM32 63c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm57-13c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-9-21c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM60 91c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM35 41c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2z' fill='%237B4F2E' fill-opacity='1' fill-rule='evenodd'/%3E%3C/svg%3E")`,
        }}
      />

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6">
        {/* Header */}
        <div className="text-center mb-14">
          <motion.span
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5 }}
            className="text-[#7B4F2E] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase"
          >
            ¿Qué ofrecemos?
          </motion.span>
          <motion.h2
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="font-['Libre_Baskerville'] text-4xl lg:text-5xl font-bold text-[#2C1A0E] mt-3 mb-4"
          >
            Nuestros Servicios
          </motion.h2>
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.15 }}
            className="text-[#8C6E56] font-['Source_Sans_3'] text-lg max-w-2xl mx-auto"
          >
            Desde mudanzas residenciales completas hasta almacenamiento seguro — todo lo que necesita para su traslado en un solo lugar.
          </motion.p>
        </div>

        {/* Service cards */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8">
          {siteConfig.services.map((service, i) => {
            const Icon = iconMap[service.icon]
            return (
              <motion.div
                key={service.id}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: i * 0.1 }}
                className="group bg-white rounded-2xl p-6 shadow-sm hover:shadow-xl border border-[#D4B896]/20 hover:border-[#7B4F2E]/20 transition-all duration-300 hover:-translate-y-1"
              >
                <div className="w-14 h-14 rounded-2xl bg-[#7B4F2E]/10 group-hover:bg-[#7B4F2E] flex items-center justify-center mb-4 transition-colors duration-300">
                  <Icon className="text-[#7B4F2E] group-hover:text-[#D4B896] text-2xl transition-colors duration-300" />
                </div>
                <h3 className="font-['Libre_Baskerville'] font-bold text-[#2C1A0E] text-xl mb-2">
                  {service.title}
                </h3>
                <p className="text-[#8C6E56] font-['Source_Sans_3'] text-sm leading-relaxed">
                  {service.description}
                </p>
              </motion.div>
            )
          })}
        </div>

        {/* CTA */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="text-center mt-12"
        >
          <a
            href={siteConfig.whatsapp}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-3 bg-[#7B4F2E] hover:bg-[#6B3E1E] text-white px-8 py-4 rounded-full font-['Source_Sans_3'] font-bold text-lg shadow-lg hover:shadow-xl transition-all duration-200 hover:-translate-y-0.5"
          >
            <FaWhatsapp size={22} />
            Cotizar mi mudanza ahora
          </a>
        </motion.div>
      </div>
    </section>
  )
}
