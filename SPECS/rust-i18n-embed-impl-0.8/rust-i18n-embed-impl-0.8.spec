# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name i18n-embed-impl
%global full_version 0.8.4
%global pkgname i18n-embed-impl-0.8

Name:           rust-i18n-embed-impl-0.8
Version:        0.8.4
Release:        %autorelease
Summary:        Rust crate "i18n-embed-impl"
License:        MIT
URL:            https://github.com/kellpossible/cargo-i18n/tree/master/i18n-embed
#!RemoteAsset:  sha256:0f2cc0e0523d1fe6fc2c6f66e5038624ea8091b3e7748b5e8e0c84b1698db6c2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/derive) >= 2.0.0
Requires:       crate(syn-2/extra-traits) >= 2.0.0
Requires:       crate(syn-2/parsing) >= 2.0.0
Requires:       crate(syn-2/printing) >= 2.0.0
Requires:       crate(syn-2/proc-macro) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "i18n-embed-impl"

%package     -n %{name}+find-crate
Summary:        Macro implementations for i18n-embed - feature "find-crate"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(find-crate-0.6/default) >= 0.6.0
Provides:       crate(%{pkgname}/find-crate) = %{version}

%description -n %{name}+find-crate
This metapackage enables feature "find-crate" for the Rust i18n-embed-impl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fluent-system
Summary:        Macro implementations for i18n-embed - feature "fluent-system" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/find-crate) = %{version}
Requires:       crate(%{pkgname}/i18n-config) = %{version}
Requires:       crate(%{pkgname}/quote) = %{version}
Provides:       crate(%{pkgname}/fluent-system) = %{version}
Provides:       crate(%{pkgname}/gettext-system) = %{version}

%description -n %{name}+fluent-system
This metapackage enables feature "fluent-system" for the Rust i18n-embed-impl crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "gettext-system" feature.

%package     -n %{name}+i18n-config
Summary:        Macro implementations for i18n-embed - feature "i18n-config"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(i18n-config-0.4/default) >= 0.4.7
Provides:       crate(%{pkgname}/i18n-config) = %{version}

%description -n %{name}+i18n-config
This metapackage enables feature "i18n-config" for the Rust i18n-embed-impl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+quote
Summary:        Macro implementations for i18n-embed - feature "quote"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(quote-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/quote) = %{version}

%description -n %{name}+quote
This metapackage enables feature "quote" for the Rust i18n-embed-impl crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
