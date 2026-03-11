import { motion } from 'framer-motion'
import { FaCheckCircle, FaWhatsapp } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

const differentiators = [
  'Atención al cliente en todos los niveles: seguridad y administración',
  'Instalaciones limpias, cómodas y bien mantenidas',
  'Comunicación activa y seguimiento al cliente',
  'Calificación perfecta de 5 estrellas en Google',
  'Respuesta rápida por WhatsApp — siempre disponibles',
  'Servicio sin letra pequeña: precio justo, calidad real',
]

export default function About() {
  return (
    <section id="nosotros" className="py-20 bg-[#3D2010]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Image side */}
          <motion.div
            initial={{ opacity: 0, x: -30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6 }}
            className="relative"
          >
            <div className="relative rounded-3xl overflow-hidden isolate" style={{ WebkitTransform: 'translateZ(0)' }}>
              <img
                src={siteConfig.images.about}
                alt="Equipo Transporte AARO trabajando"
                className="w-full h-[420px] object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-[#2C1A0E]/60 via-transparent to-transparent" />
            </div>

            {/* Floating card */}
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: 0.3 }}
              className="absolute -bottom-6 -right-4 bg-[#7B4F2E] rounded-2xl p-4 shadow-2xl"
            >
              <div className="flex items-center gap-3">
                <div className="text-3xl font-['Libre_Baskerville'] font-bold text-[#D4B896]">5.0</div>
                <div>
                  <div className="flex gap-0.5 mb-0.5">
                    {[...Array(5)].map((_, i) => (
                      <span key={i} className="text-[#D4B896] text-sm">★</span>
                    ))}
                  </div>
                  <div className="text-white/80 text-xs font-['Source_Sans_3']">Calificación Google</div>
                </div>
              </div>
            </motion.div>

            {/* Second floating card */}
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: 0.4 }}
              className="absolute -top-4 -left-4 bg-[#6B7C45] rounded-2xl p-3 shadow-xl"
            >
              <div className="text-white text-sm font-['Source_Sans_3'] font-semibold">
                🏡 Mudanzas<br />
                <span className="text-green-200 text-xs">en toda Panamá</span>
              </div>
            </motion.div>
          </motion.div>

          {/* Text side */}
          <motion.div
            initial={{ opacity: 0, x: 30 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6, delay: 0.1 }}
          >
            <span className="text-[#D4B896] text-sm font-['Source_Sans_3'] font-semibold tracking-widest uppercase">
              ¿Quiénes somos?
            </span>
            <h2 className="font-['Libre_Baskerville'] text-4xl lg:text-5xl font-bold text-white mt-3 mb-6 leading-tight">
              Más que una mudanza,
              <em className="text-[#D4B896] not-italic"> una experiencia</em>
            </h2>
            <p className="text-white/75 font-['Source_Sans_3'] text-lg leading-relaxed mb-8">
              En Transporte AARO sabemos que mudarse puede ser uno de los momentos más estresantes de la vida.
              Por eso, desde el primer contacto hasta la última caja entregada, nos comprometemos a hacer
              el proceso lo más fácil, seguro y tranquilo posible para usted y su familia.
            </p>
            <p className="text-white/70 font-['Source_Sans_3'] text-base leading-relaxed mb-8">
              Nuestros clientes nos distinguen por la calidez humana de nuestro equipo: desde el personal
              de seguridad hasta la administración, todos están comprometidos con brindar una atención
              de primera.
            </p>

            <div className="grid sm:grid-cols-2 gap-3 mb-8">
              {differentiators.map((item, i) => (
                <motion.div
                  key={i}
                  initial={{ opacity: 0, y: 10 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.4, delay: i * 0.08 }}
                  className="flex items-start gap-2"
                >
                  <FaCheckCircle className="text-[#6B7C45] mt-0.5 flex-shrink-0" />
                  <span className="text-white/80 font-['Source_Sans_3'] text-sm leading-snug">{item}</span>
                </motion.div>
              ))}
            </div>

            <a
              href={siteConfig.whatsapp}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 bg-[#7B4F2E] hover:bg-[#6B3E1E] text-white px-6 py-3 rounded-full font-['Source_Sans_3'] font-semibold transition-all duration-200 shadow-md"
            >
              <FaWhatsapp />
              Hablemos por WhatsApp
            </a>
          </motion.div>
        </div>
      </div>
    </section>
  )
}
