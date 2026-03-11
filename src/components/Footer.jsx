import { FaWhatsapp, FaPhone, FaFacebook, FaStar } from 'react-icons/fa'
import { siteConfig } from '../siteConfig'

const footerLinks = [
  { label: 'Inicio', href: '#inicio' },
  { label: 'Servicios', href: '#servicios' },
  { label: 'Nosotros', href: '#nosotros' },
  { label: 'Reseñas', href: '#resenas' },
  { label: 'Preguntas Frecuentes', href: '#faq' },
  { label: 'Contacto', href: '#contacto' },
]

export default function Footer() {
  return (
    <footer id="contacto" className="bg-[#1A0D05] pt-16 pb-8">
      {/* Top section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6">
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
          {/* Brand */}
          <div className="lg:col-span-2">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-12 h-12 rounded-xl bg-[#7B4F2E] flex items-center justify-center">
                <span className="font-['Libre_Baskerville'] font-bold text-[#D4B896] text-xl">A</span>
              </div>
              <div>
                <div className="font-['Libre_Baskerville'] font-bold text-white text-lg leading-tight">
                  Transporte AARO
                </div>
                <div className="text-[#A67A5B] text-xs font-['Source_Sans_3'] tracking-widest uppercase">
                  Mudanzas · Acarreos · Bodegas
                </div>
              </div>
            </div>
            <p className="text-white/60 font-['Source_Sans_3'] text-sm leading-relaxed mb-5 max-w-sm">
              Servicio profesional de mudanzas y acarreos en toda Panamá.
              Trato humano, instalaciones impecables y calificación perfecta de 5 estrellas.
            </p>
            <div className="flex items-center gap-1.5 mb-2">
              {[...Array(5)].map((_, i) => (
                <FaStar key={i} className="text-[#D4B896] text-sm" />
              ))}
              <span className="text-white/70 text-sm font-['Source_Sans_3'] ml-1">5.0 en Google</span>
            </div>
          </div>

          {/* Navigation */}
          <div>
            <h4 className="font-['Libre_Baskerville'] font-bold text-white text-base mb-4">Navegación</h4>
            <ul className="flex flex-col gap-2">
              {footerLinks.map((link) => (
                <li key={link.href}>
                  <a
                    href={link.href}
                    className="text-white/60 hover:text-[#D4B896] font-['Source_Sans_3'] text-sm transition-colors duration-200"
                  >
                    {link.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Contact */}
          <div>
            <h4 className="font-['Libre_Baskerville'] font-bold text-white text-base mb-4">Contacto</h4>
            <div className="flex flex-col gap-4">
              <a
                href={siteConfig.whatsapp}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-3 text-white/70 hover:text-[#25D366] transition-colors duration-200 group"
              >
                <div className="w-9 h-9 rounded-full bg-[#25D366]/10 group-hover:bg-[#25D366]/20 flex items-center justify-center transition-colors">
                  <FaWhatsapp className="text-[#25D366]" />
                </div>
                <div>
                  <div className="text-white/80 font-['Source_Sans_3'] text-sm font-semibold">{siteConfig.phone}</div>
                  <div className="text-white/50 text-xs font-['Source_Sans_3']">WhatsApp</div>
                </div>
              </a>
              <a
                href={`tel:${siteConfig.phoneClean}`}
                className="flex items-center gap-3 text-white/70 hover:text-[#D4B896] transition-colors duration-200 group"
              >
                <div className="w-9 h-9 rounded-full bg-[#7B4F2E]/20 group-hover:bg-[#7B4F2E]/30 flex items-center justify-center transition-colors">
                  <FaPhone className="text-[#D4B896] text-sm" />
                </div>
                <div>
                  <div className="text-white/80 font-['Source_Sans_3'] text-sm font-semibold">{siteConfig.phone}</div>
                  <div className="text-white/50 text-xs font-['Source_Sans_3']">Llamar</div>
                </div>
              </a>
              <a
                href={siteConfig.facebook}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-3 text-white/70 hover:text-[#1877F2] transition-colors duration-200 group"
              >
                <div className="w-9 h-9 rounded-full bg-[#1877F2]/10 group-hover:bg-[#1877F2]/20 flex items-center justify-center transition-colors">
                  <FaFacebook className="text-[#1877F2]" />
                </div>
                <div>
                  <div className="text-white/80 font-['Source_Sans_3'] text-sm font-semibold">TransporteAaro</div>
                  <div className="text-white/50 text-xs font-['Source_Sans_3']">Facebook</div>
                </div>
              </a>
            </div>
          </div>
        </div>

        {/* Divider */}
        <div className="border-t border-white/10 pt-6 flex flex-col sm:flex-row items-center justify-between gap-3">
          <p className="text-white/40 font-['Source_Sans_3'] text-xs">
            © {new Date().getFullYear()} Acarreos y Mudanzas en Panamá | Transporte AARO. Todos los derechos reservados.
          </p>
          <a
            href={siteConfig.axiom.url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-white/40 hover:text-[#D4B896] font-['Source_Sans_3'] text-xs transition-colors duration-200"
          >
            Desarrollado por {siteConfig.axiom.name}
          </a>
        </div>
      </div>
    </footer>
  )
}
