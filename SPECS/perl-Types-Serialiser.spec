Name:           perl-Types-Serialiser
Version:        1.01
Release:        1%{?dist}
Summary:        Simple data types for common serialization formats
Summary(ru):    Простые типы данных для форматов сериализации
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Types-Serialiser
Source0:        https://cpan.metacpan.org/authors/id/M/ML/MLEHMANN/Types-Serialiser-1.01.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты Perl для сборки.
# EN: Perl build toolchain.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

# RU: Зависимости модуля (используются при сборке и выполнении).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(Carp)
BuildRequires:  perl(common::sense)
BuildRequires:  perl(overload)

# RU: Зависимости времени выполнения.
# EN: Runtime dependencies.
Requires:       perl(Carp)

%description
Types::Serialiser provides small, shared data types used by common serialization
formats such as JSON or CBOR. It aims to supply tiny constants and containers
that multiple implementations can share to stay interoperable.

%description -l ru
Types::Serialiser предоставляет набор дополнительных простых типов данных,
которые используются распространёнными форматами сериализации (например, JSON
или CBOR). Идея модуля — иметь «общий словарь» маленьких констант и контейнеров,
которые могут разделять разные реализации, чтобы они были совместимы друг с
другом (interoperable) и одинаково трактовали специальные значения.

%prep
%autosetup -n Types-Serialiser-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license COPYING
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.01-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
