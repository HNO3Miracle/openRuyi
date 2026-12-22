# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jsonptr
%global full_version 0.7.1
%global pkgname jsonptr-0.7

Name:           rust-jsonptr-0.7
Version:        0.7.1
Release:        %autorelease
Summary:        Rust crate "jsonptr"
License:        MIT OR Apache-2.0
URL:            https://github.com/chanced/jsonptr
#!RemoteAsset:  sha256:a5a3cc660ba5d72bce0b3bb295bf20847ccbb40fd423f3f05b61273672e561fe
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/assign) = %{version}
Provides:       crate(%{pkgname}/delete) = %{version}
Provides:       crate(%{pkgname}/resolve) = %{version}

%description
Source code for takopackized Rust crate "jsonptr"

%package     -n %{name}+default
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/assign) = %{version}
Requires:       crate(%{pkgname}/delete) = %{version}
Requires:       crate(%{pkgname}/json) = %{version}
Requires:       crate(%{pkgname}/resolve) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+json
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(serde-json-1/alloc) >= 1.0.119
Requires:       crate(serde-json-1/default) >= 1.0.119
Provides:       crate(%{pkgname}/json) = %{version}

%description -n %{name}+json
This metapackage enables feature "json" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+miette
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "miette"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(miette-7/default) >= 7.4.0
Requires:       crate(miette-7/fancy) >= 7.4.0
Provides:       crate(%{pkgname}/miette) = %{version}

%description -n %{name}+miette
This metapackage enables feature "miette" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.203
Requires:       crate(serde-1/default) >= 1.0.203
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.203
Requires:       crate(serde-1/std) >= 1.0.203
Requires:       crate(serde-json-1/alloc) >= 1.0.119
Requires:       crate(serde-json-1/std) >= 1.0.119
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+syn
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "syn"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(syn-1/default) >= 1.0.109
Provides:       crate(%{pkgname}/syn) = %{version}

%description -n %{name}+syn
This metapackage enables feature "syn" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+toml
Summary:        Data structures and logic for resolving, assigning, and deleting by JSON Pointers (RFC 6901) - feature "toml"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(toml-0.8/default) >= 0.8.0
Provides:       crate(%{pkgname}/toml) = %{version}

%description -n %{name}+toml
This metapackage enables feature "toml" for the Rust jsonptr crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
