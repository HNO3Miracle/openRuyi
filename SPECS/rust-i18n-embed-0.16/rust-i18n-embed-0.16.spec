# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name i18n-embed
%global full_version 0.16.0
%global pkgname i18n-embed-0.16

Name:           rust-i18n-embed-0.16
Version:        0.16.0
Release:        %autorelease
Summary:        Rust crate "i18n-embed"
License:        MIT
URL:            https://github.com/kellpossible/cargo-i18n/tree/master/i18n-embed
#!RemoteAsset:  sha256:a217bbb075dcaefb292efa78897fc0678245ca67f265d12c351e42268fcb0305
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fluent-langneg-0.13/default) >= 0.13.0
Requires:       crate(intl-memoizer-0.5/default) >= 0.5.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(thiserror-1/default) >= 1.0.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "i18n-embed"

%package     -n %{name}+arc-swap
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "arc-swap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arc-swap-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/arc-swap) = %{version}

%description -n %{name}+arc-swap
This metapackage enables feature "arc-swap" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fluent
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "fluent"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fluent-0.17/default) >= 0.17.0
Provides:       crate(%{pkgname}/fluent) = %{version}

%description -n %{name}+fluent
This metapackage enables feature "fluent" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fluent-syntax
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "fluent-syntax"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fluent-syntax-0.12/default) >= 0.12.0
Provides:       crate(%{pkgname}/fluent-syntax) = %{version}

%description -n %{name}+fluent-syntax
This metapackage enables feature "fluent-syntax" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fluent-system
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "fluent-system"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/arc-swap) = %{version}
Requires:       crate(%{pkgname}/fluent) = %{version}
Requires:       crate(%{pkgname}/fluent-syntax) = %{version}
Requires:       crate(%{pkgname}/i18n-embed-impl) = %{version}
Requires:       crate(%{pkgname}/parking-lot) = %{version}
Requires:       crate(i18n-embed-impl-0.8/fluent-system) >= 0.8.4
Provides:       crate(%{pkgname}/fluent-system) = %{version}

%description -n %{name}+fluent-system
This metapackage enables feature "fluent-system" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gettext-system
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "gettext-system"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/i18n-embed-impl) = %{version}
Requires:       crate(%{pkgname}/parking-lot) = %{version}
Requires:       crate(%{pkgname}/tr) = %{version}
Requires:       crate(gettext-0.4/default) >= 0.4.0
Requires:       crate(i18n-embed-impl-0.8/gettext-system) >= 0.8.4
Requires:       crate(tr-0.1/gettext) >= 0.1.0
Provides:       crate(%{pkgname}/gettext-system) = %{version}

%description -n %{name}+gettext-system
This metapackage enables feature "gettext-system" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+i18n-embed-impl
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "i18n-embed-impl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(i18n-embed-impl-0.8/default) >= 0.8.4
Provides:       crate(%{pkgname}/i18n-embed-impl) = %{version}

%description -n %{name}+i18n-embed-impl
This metapackage enables feature "i18n-embed-impl" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+notify
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "notify" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(notify-8/default) >= 8.0.0
Provides:       crate(%{pkgname}/autoreload) = %{version}
Provides:       crate(%{pkgname}/notify) = %{version}

%description -n %{name}+notify
This metapackage enables feature "notify" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "autoreload" feature.

%package     -n %{name}+parking-lot
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "parking_lot"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Provides:       crate(%{pkgname}/parking-lot) = %{version}

%description -n %{name}+parking-lot
This metapackage enables feature "parking_lot" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rust-embed
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "rust-embed" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rust-embed-8/default) >= 8.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/rust-embed) = %{version}

%description -n %{name}+rust-embed
This metapackage enables feature "rust-embed" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+sys-locale
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "sys-locale" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sys-locale-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/desktop-requester) = %{version}
Provides:       crate(%{pkgname}/sys-locale) = %{version}

%description -n %{name}+sys-locale
This metapackage enables feature "sys-locale" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "desktop-requester" feature.

%package     -n %{name}+tr
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "tr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tr-0.1) >= 0.1.0
Provides:       crate(%{pkgname}/tr) = %{version}

%description -n %{name}+tr
This metapackage enables feature "tr" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+walkdir
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "walkdir" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(walkdir-2/default) >= 2.4.0
Provides:       crate(%{pkgname}/filesystem-assets) = %{version}
Provides:       crate(%{pkgname}/walkdir) = %{version}

%description -n %{name}+walkdir
This metapackage enables feature "walkdir" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "filesystem-assets" feature.

%package     -n %{name}+web-sys
Summary:        Traits and macros to conveniently embed localization assets into your application binary or library in order to localize it at runtime - feature "web-sys" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-sys-0.3/default) >= 0.3.0
Requires:       crate(web-sys-0.3/navigator) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0
Provides:       crate(%{pkgname}/web-sys) = %{version}
Provides:       crate(%{pkgname}/web-sys-requester) = %{version}

%description -n %{name}+web-sys
This metapackage enables feature "web-sys" for the Rust i18n-embed crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "web-sys-requester" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
